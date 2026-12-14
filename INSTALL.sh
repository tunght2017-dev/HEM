#!/data/data/com.termux/files/usr/bin/bash
set -e
cd "$(dirname "$0")"
echo "=== Cài đặt HEM (offline, local) ==="
mkdir -p data backups
chmod +x run_hem.sh
# create launcher in $PREFIX/bin if available
if [ -d "$PREFIX/bin" ]; then
  cat > "$PREFIX/bin/hem" << 'L'
#!/data/data/com.termux/files/usr/bin/bash
cd "$HOME/HEM" && exec ./run_hem.sh "$@"
L
  chmod +x "$PREFIX/bin/hem"
  echo "Đã tạo lệnh: hem"
fi
# Termux:Widget shortcut if exists
if [ -d "$HOME/.shortcuts" ]; then
  cat > "$HOME/.shortcuts/HEM" << 'L'
#!/data/data/com.termux/files/usr/bin/bash
cd "$HOME/HEM" && termux-open-url "http://127.0.0.1:8088" 2>/dev/null &
exec ./run_hem.sh
L
  chmod +x "$HOME/.shortcuts/HEM"
  echo "Đã tạo shortcut Termux:Widget: HEM"
fi
echo ""
echo "Cài đặt xong."
echo "Chạy:  hem"
echo "Hoặc:  cd ~/HEM && ./run_hem.sh"
echo "Sau đó mở trình duyệt: http://127.0.0.1:8088"
echo "Đăng nhập mặc định: admin / Admin@123"
