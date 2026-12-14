# P00_ENV - Kiểm tra môi trường

Trạng thái: NOT STARTED.
Điều kiện: phase trước đã nghiệm thu; thay đổi môi trường cần phê duyệt.

## Mục tiêu
Kiểm kê Android, ARM64, Termux, Flutter, Dart, SDK, Gradle, JDK và khả năng build. Chỉ đọc, không cài đặt hoặc sửa cấu hình. Báo cáo tương thích và rủi ro; cần người dùng duyệt.

## Đầu vào
- Master plan và đặc tả HEM đã duyệt.
- Quyết định nghiệp vụ liên quan đã đóng.
- Báo cáo phase trước và trạng thái repository.

## Công việc
1. Kiểm tra phạm vi và đường dẫn.
2. Lập danh sách file dự kiến thay đổi.
3. Sao lưu hoặc commit trước thay đổi.
4. Thực hiện đúng phạm vi phase.
5. Chạy kiểm thử phù hợp.
6. Ghi báo cáo và bằng chứng.

## Tiêu chí hoàn thành
- Đúng phạm vi; không ảnh hưởng dự án khác.
- Không còn lỗi nghiêm trọng chưa xử lý.
- Test có kết quả lưu được và có thể kiểm tra lại.
- Tài liệu, trạng thái và giới hạn được cập nhật.

## Điều kiện dừng
Dừng nếu thiếu quyết định, thiếu quyền, môi trường không tương thích,
dữ liệu có nguy cơ mất hoặc test thất bại chưa được giải thích.

## Bàn giao
Báo cáo DONE / BLOCKED / NEEDS_APPROVAL, file thay đổi,
lệnh kiểm thử, kết quả và các vấn đề còn mở.
