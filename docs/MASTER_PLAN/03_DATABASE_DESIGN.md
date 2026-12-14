# 03 - DATABASE DESIGN
Trạng thái: DRAFT - cần rà soát trước triển khai.

## 1. Nguyên tắc
SQLite là nguồn dữ liệu chính. Bật foreign_keys; dùng migration có version;
mọi nghiệp vụ nhiều bước phải transaction; lưu thời điểm theo ISO-8601 UTC
hoặc quy ước thời gian thống nhất; dùng UUID cho định danh ổn định.
Không xóa cứng dữ liệu nghiệp vụ đã phát sinh.

## 2. Nhóm bảng
- Tài khoản và quyền: users, roles, permissions, user_roles, role_permissions.
- Tổ chức: departments, positions, employees, employee_history.
- Thiết bị: equipment_categories, equipment.
- Kho: warehouses, inventory_balances, inventory_transactions.
- Bàn giao: assignments, assignment_details, returns, return_details.
- Bảo trì: maintenance_records.
- Hệ thống: audit_logs, app_settings.

## 3. Trường dữ liệu nền tảng
Mỗi bảng nghiệp vụ cần id, created_at, updated_at; bảng có vòng đời cần
status và deleted_at hoặc archived_at phù hợp. Các trường tiền/số lượng
dùng kiểu số phù hợp; không lưu số lượng bằng chuỗi hiển thị.

## 4. Quan hệ chính
- employees tham chiếu departments và positions.
- equipment tham chiếu equipment_categories.
- inventory_balances tham chiếu equipment và warehouses.
- inventory_transactions tham chiếu thiết bị, kho và loại giao dịch.
- assignments liên kết nhân viên; assignment_details liên kết thiết bị.
- returns liên kết assignment và chi tiết bàn giao.
- maintenance_records liên kết thiết bị.
- audit_logs lưu người thực hiện và loại đối tượng liên quan.

## 5. Tồn kho
Phân biệt tồn khả dụng, đã bàn giao, đang bảo trì, hư hỏng và chờ xử lý.
Không cộng thiết bị đang bảo trì hoặc hư hỏng vào tồn khả dụng.
Mỗi biến động phải có giao dịch nguồn và lịch sử; cấm tồn âm.
Điều chỉnh tồn phải có lý do và người phê duyệt theo quyền.

## 6. Thiết bị cá thể và thiết bị số lượng
Chưa chốt mô hình quản lý serial hay chỉ quản lý số lượng.
Không triển khai lẫn hai mô hình trước khi có quyết định nghiệp vụ.
Nếu quản lý cá thể, mỗi thiết bị có mã duy nhất và trạng thái riêng.

## 7. Ràng buộc và chỉ mục
Dùng UNIQUE cho mã nhân viên, mã thiết bị, mã kho và username theo chính sách.
Dùng CHECK cho số lượng không âm và các giá trị trạng thái hợp lệ.
Tạo index cho mã, trạng thái, ngày tháng, khóa ngoại và trường tìm kiếm.
Ràng buộc trả không vượt số lượng còn đang bàn giao phải kiểm tra trong
transaction ở tầng nghiệp vụ và được bảo vệ bằng kiểm thử.

## 8. Migration
Mỗi migration có version tăng đơn điệu, có kiểm thử từ schema cũ lên mới.
Không chỉnh sửa migration đã phát hành; tạo migration mới để thay đổi.
Sao lưu trước nâng cấp dữ liệu quan trọng.

## 9. Câu hỏi OPEN
Chưa chốt: một hay nhiều thiết bị; số lượng hay serial; nhiều kho;
đính kèm ảnh; nhập Excel; mẫu in biên bản; đồng bộ nhiều thiết bị.
