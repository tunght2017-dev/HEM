#!/data/data/com.termux/files/usr/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src"
HOST="${HEM_HOST:-127.0.0.1}"
PORT="${HEM_PORT:-8088}"
URL="http://${HOST}:${PORT}"
echo "HEM đang khởi động tại $URL"
if command -v termux-open-url >/dev/null 2>&1; then
  (sleep 1; termux-open-url "$URL" >/dev/null 2>&1 || true) &
fi
python3 -m hem.main --host "$HOST" --port "$PORT" "$@"
