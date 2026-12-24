#!/bin/sh
# Offline test dependencies only. No downloads of media, models or ASR runtimes.
set -eu
cd "$(dirname "$0")/.."
for tool in ffmpeg ffprobe; do
    command -v "$tool" >/dev/null || { echo "Install $tool for video tests." >&2; exit 1; }
done
if [ -L .venv ] || { [ -e .venv ] && [ ! -f .venv/pyvenv.cfg ]; }; then
    echo "Expected a worktree-local .venv directory." >&2
    exit 1
fi
if [ ! -e .venv ]; then
    if command -v uv >/dev/null; then
        uv venv --python 3.11 .venv
    else
        python3 -m venv .venv
    fi
fi
python=.venv/bin/python
"$python" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) and sys.prefix != sys.base_prefix else "Use a Python 3.11+ virtual environment.")'
pillow=$(grep '^Pillow==' skills/video-understanding/requirements.txt)
set -- -r skills/obsidian-vault-health/requirements.txt "$pillow"
if command -v uv >/dev/null; then
    UV_CONCURRENT_INSTALLS=1 uv pip install --python "$python" "$@"
else
    "$python" -m pip install "$@"
fi
"$python" -B -c 'import yaml, PIL.Image'
