# 03 – ĐẶC TẢ CƠ SỞ DỮ LIỆU (BẢN NGUỒN + CỔNG TRIỂN KHAI)

**Trạng thái:** DRAFT; chưa được duyệt migration.  
**Nguồn chi tiết:** `SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md`, phần E4; kế hoạch DOCX, giai đoạn DB.

## 1. Nguyên tắc
- Mô hình dưới đây là mô hình logic ban đầu từ hồ sơ nguồn, không phải schema đã chốt.
- Không tự thêm trường nhạy cảm hoặc bắt buộc.
- Không chạy migration đầu tiên trước khi các quyết định ảnh hưởng schema được CONFIRMED.
- Bật foreign keys; index cho mã và cột lọc; migration có version; transaction; integrity test.
- Không xóa cứng dữ liệu nghiệp vụ đã phát sinh giao dịch.
- Ledger là nguồn sự thật cho tồn; không cho sửa số dư trực tiếp.
- Giao dịch kho phải atomic; sai sót dùng giao dịch đảo/điều chỉnh được duyệt.

## 2. Mô hình logic nguồn (trích nguyên văn)
## E4. Cơ sở dữ liệu — mô hình logic ban đầu

Đây là mô hình khởi tạo để thiết kế; kiểu dữ liệu, chỉ mục, ràng buộc và trường chính thức phải được rà soát trước migration.

### Bảng `users`
- `id` TEXT PRIMARY KEY
- `username` TEXT NOT NULL UNIQUE
- `password_hash` TEXT NOT NULL
- `display_name` TEXT NOT NULL
- `role_id` TEXT NOT NULL
- `is_active` INTEGER NOT NULL
- `created_at` TEXT NOT NULL
- `updated_at` TEXT NOT NULL
- Không có trường lưu mật khẩu rõ.

### Bảng `roles`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `name` TEXT NOT NULL
- `description` TEXT
- `is_active` INTEGER NOT NULL

### Bảng `permissions`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `description` TEXT

### Bảng `role_permissions`
- `role_id` TEXT NOT NULL
- `permission_id` TEXT NOT NULL
- PRIMARY KEY (`role_id`, `permission_id`)
- Khóa ngoại tới roles và permissions.

### Bảng `departments`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `name` TEXT NOT NULL
- `parent_id` TEXT NULL
- `description` TEXT
- `is_active` INTEGER NOT NULL
- `created_at`, `updated_at` TEXT NOT NULL

### Bảng `positions`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `name` TEXT NOT NULL
- `description` TEXT
- `is_active` INTEGER NOT NULL

### Bảng `employees`
- `id` TEXT PRIMARY KEY
- `employee_code` TEXT NOT NULL UNIQUE
- `full_name` TEXT NOT NULL
- `date_of_birth` TEXT NULL
- `gender` TEXT NULL
- `phone` TEXT NULL
- `email` TEXT NULL
- `address` TEXT NULL
- `department_id` TEXT NULL
- `position_id` TEXT NULL
- `hire_date` TEXT NULL
- `employment_status` TEXT NOT NULL
- `notes` TEXT NULL
- `created_at`, `updated_at` TEXT NOT NULL
- `created_by`, `updated_by` TEXT NULL

### Bảng `employee_history`
- `id` TEXT PRIMARY KEY
- `employee_id` TEXT NOT NULL
- `change_type` TEXT NOT NULL
- `old_value_json` TEXT NULL
- `new_value_json` TEXT NULL
- `effective_date` TEXT NOT NULL
- `reason` TEXT NULL
- `created_by` TEXT NULL
- `created_at` TEXT NOT NULL

### Bảng `equipment_categories`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `name` TEXT NOT NULL
- `description` TEXT NULL
- `is_active` INTEGER NOT NULL

### Bảng `warehouses`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `name` TEXT NOT NULL
- `location` TEXT NULL
- `manager_employee_id` TEXT NULL
- `is_active` INTEGER NOT NULL

### Bảng `equipment`
- `id` TEXT PRIMARY KEY
- `asset_code` TEXT NOT NULL UNIQUE
- `name` TEXT NOT NULL
- `category_id` TEXT NULL
- `unit` TEXT NOT NULL
- `brand_model` TEXT NULL
- `serial_number` TEXT NULL
- `purchase_date` TEXT NULL
- `purchase_cost` NUMERIC NULL
- `source` TEXT NULL
- `condition_status` TEXT NOT NULL
- `asset_status` TEXT NOT NULL
- `notes` TEXT NULL
- `created_at`, `updated_at` TEXT NOT NULL

### Bảng `inventory_documents`
- `id` TEXT PRIMARY KEY
- `document_code` TEXT NOT NULL UNIQUE
- `document_type` TEXT NOT NULL
- `warehouse_id` TEXT NOT NULL
- `document_date` TEXT NOT NULL
- `status` TEXT NOT NULL
- `source_or_recipient` TEXT NULL
- `reason` TEXT NULL
- `created_by` TEXT NOT NULL
- `approved_by` TEXT NULL
- `created_at`, `updated_at` TEXT NOT NULL

### Bảng `inventory_document_lines`
- `id` TEXT PRIMARY KEY
- `document_id` TEXT NOT NULL
- `equipment_id` TEXT NOT NULL
- `quantity` NUMERIC NOT NULL
- `unit` TEXT NOT NULL
- `unit_cost` NUMERIC NULL
- `notes` TEXT NULL
- `CHECK(quantity > 0)`

### Bảng `stock_transactions`
- `id` TEXT PRIMARY KEY
- `document_id` TEXT NOT NULL
- `document_line_id` TEXT NULL
- `warehouse_id` TEXT NOT NULL
- `equipment_id` TEXT NOT NULL
- `transaction_type` TEXT NOT NULL
- `quantity_delta` NUMERIC NOT NULL
- `occurred_at` TEXT NOT NULL
- `created_by` TEXT NOT NULL
- `created_at` TEXT NOT NULL
- Giao dịch đã ghi sổ không được sửa/xóa tùy tiện; sai sót phải có giao dịch đảo/điều chỉnh được duyệt.

### Bảng `assignments`
- `id` TEXT PRIMARY KEY
- `document_code` TEXT NOT NULL UNIQUE
- `employee_id` TEXT NULL
- `department_id` TEXT NULL
- `status` TEXT NOT NULL
- `issued_at` TEXT NOT NULL
- `issued_by` TEXT NOT NULL
- `returned_at` TEXT NULL
- `returned_by` TEXT NULL
- `notes` TEXT NULL

### Bảng `assignment_lines`
- `id` TEXT PRIMARY KEY
- `assignment_id` TEXT NOT NULL
- `equipment_id` TEXT NOT NULL
- `quantity` NUMERIC NOT NULL
- `condition_on_issue` TEXT NULL
- `condition_on_return` TEXT NULL
- `accessories_json` TEXT NULL

### Bảng `stocktaking_sessions`
- `id` TEXT PRIMARY KEY
- `code` TEXT NOT NULL UNIQUE
- `warehouse_id` TEXT NULL
- `started_at` TEXT NOT NULL
- `completed_at` TEXT NULL
- `status` TEXT NOT NULL
- `created_by` TEXT NOT NULL
- `notes` TEXT NULL

### Bảng `stocktaking_lines`
- `id` TEXT PRIMARY KEY
- `session_id` TEXT NOT NULL
- `equipment_id` TEXT NOT NULL
- `system_quantity` NUMERIC NOT NULL
- `actual_quantity` NUMERIC NULL
- `difference` NUMERIC NULL
- `notes` TEXT NULL
- `checked_by` TEXT NULL
- `checked_at` TEXT NULL

### Bảng `maintenance_records`
- `id` TEXT PRIMARY KEY
- `equipment_id` TEXT NOT NULL
- `maintenance_type` TEXT NOT NULL
- `description` TEXT NOT NULL
- `status` TEXT NOT NULL
- `reported_at` TEXT NOT NULL
- `assigned_to` TEXT NULL
- `completed_at` TEXT NULL
- `cost` NUMERIC NULL
- `result` TEXT NULL
- `created_by` TEXT NOT NULL

### Bảng `attachments`
- `id` TEXT PRIMARY KEY
- `owner_type` TEXT NOT NULL
- `owner_id` TEXT NOT NULL
- `file_name` TEXT NOT NULL
- `relative_path` TEXT NOT NULL
- `mime_type` TEXT NULL
- `file_size` INTEGER NOT NULL
- `created_at` TEXT NOT NULL
- Không lưu đường dẫn tuyệt đối phụ thuộc thiết bị.

### Bảng `audit_logs`
- `id` TEXT PRIMARY KEY
- `user_id` TEXT NULL
- `action` TEXT NOT NULL
- `entity_type` TEXT NOT NULL
- `entity_id` TEXT NULL
- `before_json` TEXT NULL
- `after_json` TEXT NULL
- `result` TEXT NOT NULL
- `created_at` TEXT NOT NULL

### Bảng `app_settings`
- `key` TEXT PRIMARY KEY
- `value` TEXT NOT NULL
- `updated_at` TEXT NOT NULL

**Quy tắc thiết kế DB bắt buộc**
- Bật foreign key enforcement.
- Có index cho mã, tên và các cột lọc thường xuyên.
- Dùng migration có số phiên bản.
- Migration phải chạy trong transaction khi khả thi.
- Không dùng migration phá hủy dữ liệu nếu chưa có bản sao lưu và phê duyệt.
- Kiểm thử tạo mới DB, nâng cấp DB cũ, rollback khi lỗi và khôi phục backup.
- Rà soát lại mô hình quan hệ trước khi migration đầu tiên được duyệt.



## 3. Checklist bắt buộc trước migration v1
- [ ] Xác nhận D-001: local single-device hay multi-device/shared database.
- [ ] Xác nhận D-002: số kho, kho con, vị trí.
- [ ] Xác nhận D-003: thiết bị cá thể/serial, số lượng hay kết hợp.
- [ ] Xác nhận đơn vị tính và cho phép số lẻ.
- [ ] Xác nhận trạng thái employee/equipment/document.
- [ ] Xác nhận workflow draft/posted/approved và người duyệt.
- [ ] Rà soát PK/FK/UNIQUE/CHECK/NOT NULL và ON DELETE.
- [ ] Rà soát index theo truy vấn thực tế.
- [ ] Quy định timestamps/timezone và ID generation.
- [ ] Xác định attachment storage/backup nếu D-004 chưa chốt thì để module attachment ngoài schema core.
- [ ] Tạo ERD hoặc quan hệ dạng text, data dictionary và migration plan.
- [ ] Test create fresh DB, migrate upgrade, rollback/failure atomicity, FK, uniqueness, check constraints.
- [ ] Có backup test DB trước mọi migration có thể tác động dữ liệu.

## 4. Bản đồ phụ thuộc bảng → module
| Bảng | Module | Phụ thuộc quyết định |
|---|---|---|
| users, roles, permissions, role_permissions | AUTH | D-008, D-009, Q-04/Q-05 |
| departments, positions | ORG | cấu trúc tổ chức, lịch sử |
| employees, employee_history | HR | Q-06/Q-07, privacy |
| equipment_categories, equipment | EQ | D-003, Q-08/Q-09 |
| warehouses | INV | D-002, Q-10 |
| inventory_documents, inventory_document_lines, stock_transactions | INV | D-002, D-003, Q-11/Q-12 |
| assignments, assignment_lines | ASG | D-003, Q-12/Q-13 |
| stocktaking_sessions, stocktaking_lines | STK | D-002/D-003, Q-12 |
| maintenance_records | MNT | trạng thái thiết bị và workflow |
| attachments | DOC | D-004, Q-15 |
| audit_logs | AUD | quyền, retention |
| app_settings | CORE | chỉ lưu cấu hình không bí mật |

## 5. Định nghĩa xong khi
Có schema SQL cụ thể, data dictionary, ERD, migration version 1, index/constraint rationale, transaction rules, test fixtures, migration tests và người dùng duyệt. Không dùng “mã compile thành công” làm bằng chứng DB đạt.
