# 07 - TEST STRATEGY
Trạng thái: DRAFT.

## 1. Các lớp kiểm thử
Unit: use case, quy tắc tồn kho, quyền và validation.
Repository: mapping và truy vấn SQLite.
Migration: nâng cấp schema và bảo toàn dữ liệu.
Widget: form, danh sách, trạng thái và điều hướng.
Integration: luồng nghiệp vụ xuyên module.
Regression: kiểm tra chức năng đã nghiệm thu không bị hỏng.

## 2. Ca kiểm thử trọng yếu
Không cho tồn kho âm; không trả vượt bàn giao; transaction rollback
khi một bước thất bại; thiết bị bảo trì không khả dụng để bàn giao;
người không có quyền không thể gọi nghiệp vụ trái phép.
Backup sai checksum phải bị từ chối; restore lỗi không làm mất dữ liệu cũ.

## 3. Dữ liệu kiểm thử
Dùng dữ liệu giả lập, không dùng dữ liệu nhân sự thật trong log hoặc báo cáo.
Có dữ liệu biên: rỗng, trùng mã, số lượng lớn, ngày không hợp lệ.

## 4. Báo cáo
Mỗi đợt kiểm thử ghi phiên bản, môi trường, lệnh chạy, tổng số test,
pass/fail/skip và lỗi còn mở. Không tuyên bố đạt nếu chưa có log chứng minh.
