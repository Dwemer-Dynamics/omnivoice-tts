#!/bin/bash
# Regenerate the hashed uv lock file that ddistro_component installs from (OmniVoice runs on CUDA only).
# Usage: scripts/lock.sh [path/to/uv]   (uv 0.13.15, the version DwemerDistro Core pins)
set -euo pipefail

cd "$(dirname "$0")/.."
uv="${1:-uv}"
"$uv" pip compile --quiet --python-version 3.11 --python-platform x86_64-manylinux_2_28 --torch-backend cu128 --generate-hashes --no-header --no-annotate locks/cu128.in -o locks/cu128.txt
