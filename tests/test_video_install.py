"""Check the bundled video skill in disposable host directories only."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'skills' / 'video-understanding'


def snapshot(directory):
    return {file.relative_to(directory): file.read_bytes()
            for file in directory.rglob('*') if file.is_file()}


class VideoInstallTests(unittest.TestCase):
    def test_host_layouts_and_overwrite_refusal(self):
        expected = snapshot(SOURCE)
        for name in ('SKILL.md', 'agents/openai.yaml', 'requirements.txt', 'LICENSE',
                     'references/setup.md', 'scripts/prepare_video.py'):
            self.assertIn(Path(name), expected)
        for host, folder in [('codex', 'custom-codex'), ('claude-code', '.claude')]:
            with self.subTest(host=host), tempfile.TemporaryDirectory() as tmp:
                home = Path(tmp)
                env = dict(os.environ, HOME=tmp, USERPROFILE=tmp,
                           CODEX_HOME=str(home / 'custom-codex'))
                args = [sys.executable, str(ROOT / 'tools/install_video.py'), '--host', host]
                subprocess.run(args, env=env, check=True, capture_output=True)
                installed = home / folder / 'skills' / SOURCE.name
                self.assertEqual(snapshot(installed), expected)
                (installed / 'SKILL.md').write_bytes(b'local change')
                before = snapshot(installed)
                retry = subprocess.run(args, env=env, capture_output=True)
                self.assertNotEqual(retry.returncode, 0)
                self.assertIn(b'Already exists', retry.stderr)
                self.assertEqual(snapshot(installed), before)
