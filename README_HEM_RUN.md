# HEM - Hướng dẫn chạy (MVP cục bộ)

Ứng dụng quản lý nhân sự & thiết bị (offline-first, SQLite cục bộ), chạy trên Termux/MagicPad.

## Chạy
```bash
cd ~/HEM
./run_hem.sh
```
Mặc định: http://127.0.0.1:8088

Tuỳ chọn:
```bash
HEM_PORT=8090 ./run_hem.sh
./run_hem.sh --db ./data/hem.db --host 127.0.0.1 --port 8088
./run_hem.sh --init-db --db ./data/hem.db
```

## Đăng nhập mặc định (chỉ tạo khi DB trống)
- user: `admin`
- pass: `Admin@123`

## Dữ liệu
- DB mặc định: `~/HEM/data/hem.db` (được tạo tự động).
- Sao lưu thủ công: copy file `data/hem.db` khi app đang tắt.

## Kiểm thử
```bash
cd ~/HEM
PYTHONPATH=src python3 -m unittest discover -s src/hem/tests -p 'test_*.py'
```

## Giới hạn (MVP)
- Chạy cục bộ, chưa có APK native Android.
- D-001..D-010 còn OPEN (xem `docs/AUDIT/05_DECISION_REGISTER_REVIEW.md`).
- Cần đổi mật khẩu admin và rà soát quyền/luồng trước dùng dữ liệu thật.
