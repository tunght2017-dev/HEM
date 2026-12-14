# 03 – HỢP ĐỒNG THỰC THI OPENCODE CHO HEM

## 1. Workspace fence
- Workspace duy nhất: `~/HEM`.
- Trước mỗi task chạy `pwd -P`; chuẩn hóa đường dẫn và từ chối path traversal.
- Không đọc/ghi dự án khác ngoài thao tác chỉ đọc môi trường được người dùng cho phép.
- Không sửa global OpenCode config, shell profile, JAVA_HOME mặc định hoặc Android SDK của dự án khác.

## 2. Quy trình một task
1. Đọc tài liệu nguồn và task card.
2. Kiểm tra trạng thái workspace/Git.
3. Báo file allowlist và lệnh dự kiến.
4. Chờ người dùng xác nhận task nếu task có sửa file/cài package/network/migration.
5. Tạo checkpoint/backup.
6. Thực hiện đúng task.
7. Chạy tests.
8. Kiểm tra diff.
9. Ghi report/evidence.
10. Dừng, không tự chạy task kế tiếp.

## 3. Lệnh và hành động cần xin phép
Cần xin phép trước: cài package, tải SDK/Flutter, truy cập network, sửa cấu hình, migration, thao tác DB, tạo key, build release, chia sẻ dữ liệu, xóa/di chuyển/ghi đè.
Không bao giờ chạy tự động: `rm -rf`, `git reset --hard`, `git clean -fdx`, xóa database, xóa backup, xóa thư mục dự án, lệnh ngoài workspace.

## 4. Repair policy
- Tối đa 3 vòng sửa cho cùng lỗi/task.
- Mỗi vòng phải có diff và chạy lại test thất bại.
- Không lặp nguyên lệnh khi không có thay đổi.
- Sau 3 lần không đạt: BLOCKED, ghi nguyên văn lỗi, không tự chuyển task.

## 5. Status policy
- `NOT_STARTED`, `IN_PROGRESS`, `BLOCKED`, `FAILED`, `PASSED`.
- `APPROVED` là cờ nghiệm thu do người dùng cập nhật, không phải OpenCode.
- Không ghi `DONE` chung chung; ghi task ID, trạng thái và evidence.

## 6. Chỉ thị khởi động được phép
Nhiệm vụ đầu tiên chỉ là đọc toàn bộ tài liệu và tạo báo cáo đối chiếu; không viết source, không cài công cụ, không thay đổi tài liệu gốc. Sau khi người dùng duyệt báo cáo, mới giao task HEM-ENV/PROJ đầu tiên.
