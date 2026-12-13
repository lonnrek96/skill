# Verification status / 驗證狀態

This file records verification for the collection and distinguishes tool checks
from actual agent integration. No real notes, credentials or private reports
are used in tests.

## Obsidian Vault Health

| Check | Evidence / status |
| --- | --- |
| Checker, privacy and regression tests | 44 tests passed locally on macOS, Python 3.9 |
| Codex and Claude Code project directory installation | Verified from the published collection using the sample vault. Both installations reported the two expected findings. |
| Quick installer with a new venv | Real local dependency install and execution passed; runtime paths ignored by Git |
| Existing-install protection | Tested: no overwrite or partial second installation |
| Exclusions, Markdown, aggregate reports | Local behavior tests |
| Skill format and public-file pattern scan | Local check; bounded patterns, not a complete secrets guarantee |
| Real Codex discovery and invocation | Pending; direct script execution is not discovery evidence |
| Real Claude Code discovery and invocation | Pending; requires Claude Code access |
| Linux / macOS / Windows, Python 3.9 and 3.13 | All six [collection checks](https://github.com/lonnrek96/skill/actions/runs/47265976170) passed. Windows skips the POSIX-only FIFO test. |

## Reproduce local checks

Use a Python environment with PyYAML:

```sh
python -m unittest discover -s tests -v
python tools/check_package.py
```

The package check uses Git's tracked and non-ignored files. Run it inside a Git
checkout. It prints file locations and categories, never matched secrets.

## Real-host acceptance steps

Use a temporary project directory and the fictional `examples/vault` only. Keep
any resulting report local. No account sharing or private vault is needed.

1. Run `install.py` for the intended host, using a new environment outside the
   vault or an existing Python with PyYAML.
2. Start a fresh host session in that project. Confirm the skill appears in the
   host's selector or command list. This step requires the real host.
3. In Codex, invoke `$obsidian-vault-health`; in Claude Code, invoke
   `/obsidian-vault-health`. Explicitly provide the demo vault's absolute path.
4. Ask for a read-only report. Expect two notes, one `missing-link` and one
   `missing-anchor`. Verify the note files remain unchanged.
5. Ask for `--exclude Guide.md`. The explicit heading links into Guide become
   informational `excluded-target` findings; the missing note remains an error.
6. Request Markdown with `--language zh-TW`, then `--summary-only`. Confirm the
   summary has counts without note names, paths or link targets.
7. Record host/version, OS, Python, commands and observed results. Distinguish
   host discovery, model execution and report interpretation. A successful
   command copied by a person does not prove automatic skill selection.

Claude Code access is not required for checker, installation, format or privacy
tests. Leave real Claude Code steps pending until an authorized tester with access
performs them. Never silently substitute API billing or another provider.

中文說明：本機測試使用虛構資料。安裝目錄與程式可執行，不等於 AI 工具已辨識並正確呼叫技能。
兩種工具的真實操作與遠端 CI 結果，必須分別取得證據後才標示通過。

## Remote checker evidence

The published collection at `lonnrek96/skill` contains the installer, sample
vault, tests, and both manuals. [The migration run](https://github.com/lonnrek96/skill/actions/runs/47264481450)
passed all six jobs. The [original repository](https://github.com/lonnrek96/obsidian-vault-health)
is archived.

[GitHub Actions run 43020052686](https://github.com/lonnrek96/obsidian-vault-health/actions/runs/43020052686) passed all six OS/Python combinations on `c186ccd8ffc4e72a1bfd4a3f9ffd2ac8114a3e30`. Linux uses Ubuntu 24.04 because Python 3.9 packages are not available on Ubuntu 26.04. Windows local paths and encoded `file:` URIs are handled using the platform pathname conversion. This is checker/installation evidence, not real AI-host discovery or model behavior evidence.

## Mac Storage Cleanup

Verified on 2026-12-07 for [version 1.0.0](https://github.com/lonnrek96/skill/blob/0e98403/skills/mac-storage-cleanup/SKILL.md).

| Check | Evidence / status |
| --- | --- |
| Skill format and safety | The Codex and SkillHub validators passed. SkillSpector 2.12.0 covered the full package with no findings. |
| Public installation | Skills CLI 1.10.1 installed the published skill into an isolated Codex project. The installed `SKILL.md` matched the published file byte for byte. |
| Node.js support | The installation completed under Node.js 22.15.0 with an engine warning. Skills CLI 1.10.1 declares Node.js 22.20.0 or later. Use a supported version for installation. |
| Collection regression | All six [GitHub Actions jobs](https://github.com/lonnrek96/skill/actions/runs/47769246023) passed for the published commit. |
| Host behavior | Automatic discovery and execution of the public package in a fresh agent session have not been tested. The release checks did not run a disk cleanup. |

## Video Understanding

Integrated on 2026-12-13 from [99de457](https://github.com/lonnrek96/video-understanding/commit/99de4573802b0e08352ff575c99e74a0571db759). The processing script, tests, original validation notes and [license](../skills/video-understanding/LICENSE) match the source. The collection includes the installer as `tools/install_video.py`, adds license metadata and pins direct dependencies to the versions in the tested Python 3.11 environment.

- On macOS, Skills CLI 1.10.1 discovered all four skills locally. Selecting only `video-understanding` in a temporary project copied all nine files into both Codex and Claude Code layouts. Both copies matched the package byte for byte.
- The Python installer also passed both temporary host layouts and refused to overwrite a modified installation. The collection suite passed 45 tests on Python 3.9. The package checker verified metadata and local references across all four skills.
- The eight offline tests passed on Python 3.11 in the source directory and both installed copies. They exercise real FFmpeg, caption alignment, recovery, media limits and simulated remote responses. Reproduce with FFmpeg, ffprobe and Pillow available.

```sh
python3 -B -m unittest discover -s skills/video-understanding/scripts/tests -v
```

The [original validation record](../skills/video-understanding/references/validation.md) describes separate trials. This integration did not test live host invocation, native media input, network video retrieval or fresh Whisper transcription. Keep user media and run output outside the repository.
