# 08 - OPENCODE EXECUTION CONTRACT
Trạng thái: DRAFT - chỉ áp dụng sau khi người dùng duyệt.

## 1. Phạm vi
OpenCode chỉ làm việc trong thư mục dự án HEM được chỉ định.
Không truy cập hoặc sửa AI-DOCUMENT, AI-DOCUMENT-ANDROID, V7, V9
hay cấu hình dùng chung nếu không có phê duyệt riêng.

## 2. Trước mỗi thay đổi
Đọc master plan, đặc tả liên quan và trạng thái git.
Kiểm tra đường dẫn làm việc. Sao lưu hoặc tạo commit trước thay đổi.
Nêu mục tiêu, file dự kiến sửa và cách kiểm chứng.

## 3. Khi thực thi
Thực hiện từng phase theo thứ tự. Không tự ý bỏ qua P00.
Không cài/gỡ package hoặc thay toolchain khi chưa được duyệt.
Không tự suy diễn các quyết định OPEN.
Không gửi dữ liệu nhân sự ra ngoài thiết bị.

## 4. Sau mỗi thay đổi
Chạy test phù hợp; ghi kết quả và file thay đổi.
Nếu lỗi, dừng, báo nguyên nhân và đề xuất phương án an toàn.
Không tiếp tục mở rộng lỗi chưa xử lý.

## 5. Báo cáo
Báo rõ DONE, BLOCKED hoặc NEEDS_APPROVAL.
Nêu bằng chứng, lệnh đã chạy, test và giới hạn.
Không tuyên bố build thành công nếu chưa có APK kiểm chứng.
