#!/usr/bin/env bash
# Quick health check for the video editing toolchain.
cd "$(dirname "$0")/.."
set -o pipefail
chk(){ if out=$("${@:2}" 2>&1 | head -1) && [ -n "$out" ]; then echo "[OK]   $1: $out"; else echo "[FAIL] $1: $out"; fi; }
chk FFmpeg ffmpeg -version
chk yt-dlp yt-dlp --version
chk Whisper whisper --help
chk Remotion remotion versions
chk Hyperframes hyperframes --version
chk Openverse python3 tools/openverse.py search whoosh --n 1
