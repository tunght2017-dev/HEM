#!/data/data/com.termux/files/usr/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src"
python3 -m hem.main --host 127.0.0.1 --port "${HEM_PORT:-8088}" "$@"
