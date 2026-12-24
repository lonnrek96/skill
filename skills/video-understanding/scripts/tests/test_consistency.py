"""Offline fault injection for acquisition, checkpoints and final publication."""
import json
import os
from pathlib import Path
import tempfile
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_pipeline import video


class ConsistencyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.output = self.root / 'run'
        self.args = SimpleNamespace(input='https://example.invalid/test', output=str(self.output),
                                    subtitle=None, language=None, model='base', skip_asr=True,
                                    interval=1, max_frames=5, max_scenes=0, max_duration=60, resume=False)
        def acquire(url, output, args):
            media, sub = output / 'media.mp4', output / 'caption.en.srt'
            media.write_bytes(b'fixture')
            sub.write_text('00:01 --> 00:02\nexample')
            return dict(media=str(media), subtitle=str(sub), metadata={}, source='fixture', warnings=[])
        for mock in (patch.object(video.shutil, 'which', return_value='fixture'),
                     patch.object(video, 'acquire', acquire),
                     patch.object(video, 'probe', return_value={'format': {'duration': 5},
                                                                'streams': [{'codec_type': 'video'}]}),
                     patch.object(video, 'visual_evidence', return_value=dict(
                         frames=[], spacing=1, overview={'sheets': []}, warnings=[]))):
            mock.start()
            self.addCleanup(mock.stop)

    def test_relocated_download_uses_verified_files_including_legacy_paths(self):
        video.prepare(self.args)
        run = self.output / 'run.json'
        saved = json.loads(run.read_text())
        self.assertEqual(saved['schema'], 3)
        value = saved['stages']['acquire']['value']
        for key in ('media', 'subtitle'):
            self.assertFalse(Path(value[key]).is_absolute())
            value[key] = str(self.output / value[key])
        saved['schema'] = 2
        run.write_text(json.dumps(saved))
        moved = self.output.rename(self.root / 'moved')
        self.args.resume, self.args.output = True, str(moved)
        with patch.object(video, 'transcribe', wraps=video.transcribe) as speech:
            video.prepare(self.args)
        self.assertEqual(Path(speech.call_args.args[0]), moved / 'media.mp4')
        self.assertEqual(Path(speech.call_args.args[3]), moved / 'caption.en.srt')
        self.assertEqual(json.loads((moved / 'manifest.json').read_text())['media'], str(moved / 'media.mp4'))

    def test_new_download_resumes_only_from_verified_relative_paths(self):
        video.prepare(self.args)
        moved = self.output.rename(self.root / 'moved')
        self.args.resume, self.args.output = True, str(moved)
        video.prepare(self.args)
        manifest = json.loads((moved / 'manifest.json').read_text())
        self.assertEqual(manifest['media'], str(moved / 'media.mp4'))
        run = moved / 'run.json'
        saved = json.loads(run.read_text())
        saved['stages']['acquire']['value']['media'] = str(self.output / 'media.mp4')
        run.write_text(json.dumps(saved))
        with self.assertRaisesRegex(ValueError, 'not covered'):
            video.prepare(self.args)
        self.assertFalse((moved / 'manifest.json').exists())

    def test_lock_write_failure_closes_descriptor_and_allows_retry(self):
        descriptors = []
        def fail(fd, data):
            descriptors.append(fd)
            raise OSError('pid')
        with patch.object(os, 'write', fail), self.assertRaisesRegex(OSError, 'pid'):
            video.prepare(self.args)
        try:
            with self.assertRaises(OSError):
                os.fstat(descriptors[0])
        finally:
            if (self.output / '.prepare.lock').exists():
                os.close(descriptors[0])
        self.assertFalse(self.output.exists())
        video.prepare(self.args)

    def test_initial_checkpoint_failure_allows_retry(self):
        with patch.object(video, 'write_json', side_effect=OSError('disk')), self.assertRaises(OSError):
            video.prepare(self.args)
        self.assertFalse(self.output.exists())
        video.prepare(self.args)

    def test_concurrent_resume_cannot_remove_active_lock(self):
        video.prepare(self.args)
        self.args.resume = True
        started, release = threading.Event(), threading.Event()
        def wait(media):
            started.set()
            self.assertTrue(release.wait(5))
            return {'format': {'duration': 5}, 'streams': [{'codec_type': 'video'}]}
        with patch.object(video, 'probe', wait), video.concurrent.futures.ThreadPoolExecutor(1) as pool:
            writer = pool.submit(video.prepare, self.args)
            try:
                self.assertTrue(started.wait(5))
                with self.assertRaises(FileExistsError):
                    video.prepare(self.args)
                self.assertTrue((self.output / '.prepare.lock').is_file())
            finally:
                release.set()
            writer.result(timeout=5)
        self.assertFalse((self.output / '.prepare.lock').exists())

    def test_failed_timeline_never_leaves_completion_marker(self):
        replace = os.replace
        def fail_timeline(src, dest):
            if Path(dest).name == 'timeline.md':
                raise OSError('timeline')
            return replace(src, dest)
        for resume in (False, True):
            self.args.resume = resume
            if resume:
                video.prepare(self.args)
            with patch.object(os, 'replace', fail_timeline), self.assertRaisesRegex(OSError, 'timeline'):
                video.prepare(self.args)
            self.assertFalse((self.output / 'manifest.json').exists())
            self.assertFalse(list(self.output.glob('.checkpoint-*')))

    def test_failed_checkpoint_never_committed_by_next_save(self):
        cp = video.Checkpoints(self.root, {}, False)
        with patch.object(video, 'write_json', side_effect=OSError('disk')), self.assertRaises(OSError):
            cp.save('bad', {})
        self.assertIsNone(cp.read('bad'))
        value = {'items': []}
        cp.save('good', value)
        value['items'].append('changed')
        cp.read('good')['items'].append('changed')
        self.assertEqual(cp.read('good'), {'items': []})
        self.assertIsNone(video.Checkpoints(self.root, {}, True).read('bad'))

    def test_frame_checkpoint_does_not_rewrite_full_transcript(self):
        cp = video.Checkpoints(self.root, {}, False)
        cp.save('transcript', {'segments': ['speech' * 1000]})
        frame = self.root / 'sample.jpg'
        frame.write_bytes(b'image')
        with patch.object(video, 'write_json', wraps=video.write_json) as writes:
            cp.save('frame-00000', {'path': frame.name}, [frame])
        self.assertLess(sum(len(json.dumps(c.args[1])) for c in writes.call_args_list), 1000)
        resumed = video.Checkpoints(self.root, {}, True)
        self.assertEqual(resumed.read('frame-00000'), {'path': frame.name})
        frame.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'changed'):
            resumed.read('frame-00000')

    def test_old_inline_frame_remains_readable(self):
        frame = self.root / 'sample.jpg'
        frame.write_bytes(b'image')
        value = {'path': frame.name}
        stage = {'value': value, 'files': {frame.name: video.file_hash(frame)}}
        video.write_json(self.root / 'run.json', dict(schema=2, signature={}, stages={'frame-00001': stage}))
        self.assertEqual(video.Checkpoints(self.root, {}, True).read('frame-00001'), value)

    def test_both_errors_are_reported_in_stage_order(self):
        for reverse in (True, False):
            def ordered(futures):
                return list(futures)[::-1] if reverse else list(futures)
            with patch.object(video.concurrent.futures, 'as_completed', ordered), \
                    patch.object(video, 'transcribe', side_effect=OSError('private')), \
                    patch.object(video, 'visual_evidence', side_effect=RuntimeError('private')), \
                    self.assertRaisesRegex(ValueError, 'transcript stage failed .*OSError.*visuals stage failed .*RuntimeError') as error:
                video.prepare(self.args)
            self.assertNotIn('private', str(error.exception))
            self.args.resume = True

    def test_out_of_order_and_invalid_captions(self):
        path = self.root / 'bad.srt'
        path.write_text('00:10 --> 00:12\nword\n\n00:01 --> 00:02\nword\n\n'
                        '00:0.1.2 --> 00:05\nbad\n\n00:15 --> 00:14\ninvalid')
        cp = video.Checkpoints(self.root, {}, False)
        result = video.transcribe(None, self.root, self.args, path, 'user-subtitle', cp)
        self.assertEqual([s['start'] for s in result['segments']], [1, 10])
        self.assertTrue(any('invalid' in w.lower() for w in result['warnings']))

    def test_caption_fallback_and_chinese_variants(self):
        def tracks(*keys):
            return {k: [{'ext': 'vtt'}] for k in keys}
        for requested, original, manual, auto, expected in [
                ('en', 'ja', tracks('de'), tracks('ja'), ('ja', 'automatic')),
                ('en', None, tracks('de'), tracks('ja-orig'), ('ja-orig', 'automatic')),
                ('zh-Hant', 'en', tracks('zh-CN'), tracks('zh-TW'), ('zh-TW', 'automatic')),
                ('zh-CN', 'en', tracks('zh-Hant', 'zh-Hans'), {}, ('zh-Hans', 'manual')),
                ('en', 'ja', tracks('en-GB'), tracks('en'), ('en-GB', 'manual'))]:
            with self.subTest(language=requested):
                self.assertEqual(video.select_caption_track(manual, auto, requested, original), expected)
