# 06 - BACKUP AND RECOVERY
Trạng thái: DRAFT.

## 1. Mục tiêu
Bảo vệ dữ liệu cục bộ trước lỗi ứng dụng, thiết bị hoặc thao tác người dùng.
Không coi việc sao chép file đơn thuần là bản sao lưu hợp lệ.

## 2. Thành phần backup
Gói backup gồm dữ liệu SQLite nhất quán, manifest, schema version,
thời điểm tạo, phiên bản ứng dụng và checksum.
Không đưa mật khẩu hoặc bí mật xác thực dạng rõ vào manifest.

## 3. Tạo backup
Dùng cơ chế snapshot/backup an toàn của SQLite.
Kiểm tra file sau khi tạo; báo đường dẫn và kết quả thực tế.
Không ghi đè bản backup cũ nếu chưa có xác nhận.

## 4. Khôi phục
Xác thực định dạng, checksum, schema và phiên bản.
Tạo bản sao dữ liệu hiện tại trước khi restore.
Khôi phục vào vùng tạm; kiểm tra integrity và quan hệ trước khi thay thế.
Nếu lỗi, giữ nguyên dữ liệu hiện tại và báo rõ nguyên nhân.

## 5. Chính sách
Tần suất, số bản giữ lại và vị trí lưu cần người dùng quyết định.
Không tự động tải backup lên cloud.
Kiểm thử backup/restore trên dữ liệu mẫu trước phát hành.
