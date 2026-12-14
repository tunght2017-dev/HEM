# 06 – KIẾN TRÚC ỨNG DỤNG, BẢO MẬT VÀ RANH GIỚI DỊCH VỤ

**Trạng thái:** DRAFT; technology choices require compatibility proof and approval.

## 1. Kiến trúc và kỹ thuật nguồn
## E1. Kiến trúc đề xuất

Kiến trúc phân lớp:
1. `presentation`: màn hình, widget, điều hướng, trạng thái giao diện.
2. `application`: use case và điều phối nghiệp vụ.
3. `domain`: entity, value object, quy tắc nghiệp vụ, interface repository.
4. `data`: SQLite, model chuyển đổi, repository implementation, migration.
5. `core`: logging, lỗi, bảo mật, cấu hình, tiện ích dùng chung.

Không đặt SQL, quy tắc kho hoặc kiểm tra quyền trực tiếp trong widget UI.

## E2. Công nghệ dự kiến

| Thành phần | Đề xuất | Trạng thái |
|---|---|---|
| Ngôn ngữ | Dart | PROPOSED |
| Framework | Flutter | PROPOSED |
| IDE | VS Code | CONFIRMED theo định hướng |
| AI code agent | OpenCode | CONFIRMED theo định hướng |
| AI local runtime | Ollama | PROPOSED |
| Mô hình | Qwen phù hợp phần cứng | OPEN, cần kiểm tra Lenovo |
| Database offline | SQLite | PROPOSED |
| Điều hướng | GoRouter hoặc giải pháp tương đương | PROPOSED |
| Quản lý state | Riverpod hoặc giải pháp tương đương | PROPOSED |
| Kiểm thử | flutter_test, integration_test | PROPOSED |
| Quản lý phiên bản | Git | PROPOSED/BẮT BUỘC nếu môi trường hỗ trợ |

Không thêm package trước khi kiểm tra phiên bản, giấy phép, mức độ bảo trì, khả năng tương thích và lý do cần dùng. Ghi package vào `docs/DEPENDENCIES.md` trong dự án.

## E3. Cấu trúc thư mục mục tiêu

```text
QUAN_LY_NHAN_SU_THIET_BI/
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── pubspec.yaml
├── analysis_options.yaml
├── lib/
│   ├── main.dart
│   ├── app/
│   │   ├── app.dart
│   │   ├── router.dart
│   │   └── app_providers.dart
│   ├── core/
│   │   ├── config/
│   │   ├── database/
│   │   │   ├── app_database.dart
│   │   │   ├── migrations/
│   │   │   └── seed/
│   │   ├── errors/
│   │   ├── logging/
│   │   ├── security/
│   │   ├── theme/
│   │   ├── validators/
│   │   └── utils/
│   ├── domain/
│   │   ├── entities/
│   │   ├── repositories/
│   │   ├── value_objects/
│   │   └── use_cases/
│   ├── data/
│   │   ├── models/
│   │   ├── datasources/
│   │   └── repositories/
│   ├── features/
│   │   ├── authentication/
│   │   ├── dashboard/
│   │   ├── personnel/
│   │   ├── departments/
│   │   ├── positions/
│   │   ├── equipment/
│   │   ├── warehouses/
│   │   ├── inventory/
│   │   ├── assignments/
│   │   ├── stocktaking/
│   │   ├── maintenance/
│   │   ├── documents/
│   │   ├── reports/
│   │   ├── users/
│   │   └── settings/
│   └── shared/
│       ├── widgets/
│       ├── layouts/
│       └── dialogs/
├── test/
│   ├── unit/
│   ├── widget/
│   ├── integration/
│   └── fixtures/
├── docs/
│   ├── REQUIREMENTS.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE.md
│   ├── UI_SPECIFICATION.md
│   ├── BUSINESS_RULES.md
│   ├── SECURITY.md
│   ├── TEST_PLAN.md
│   ├── DEPENDENCIES.md
│   └── USER_GUIDE.md
├── progress/
│   ├── status.json
│   ├── DASHBOARD.md
│   ├── TODO.md
│   ├── COMPLETED.md
│   ├── IN_PROGRESS.md
│   ├── BLOCKED.md
│   ├── BUGS.md
│   └── TEST_RESULTS.md
├── scripts/
└── tools/
    └── orchestrator/
```

Chỉ tạo từng tệp khi nhiệm vụ tương ứng đến; không sinh hàng loạt tệp rỗng.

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

## E5. API và ranh giới dịch vụ

Nếu ứng dụng chỉ chạy offline một thiết bị, không cần tạo REST API giả tạo chỉ để có API. Dùng interface/use case nội bộ rõ ràng:
- `EmployeeRepository`
- `DepartmentRepository`
- `PositionRepository`
- `EquipmentRepository`
- `WarehouseRepository`
- `InventoryRepository`
- `AssignmentRepository`
- `StocktakingRepository`
- `MaintenanceRepository`
- `ReportRepository`
- `UserRepository`
- `AuditRepository`
- `BackupService`

Mỗi use case nhận input có kiểu, kiểm tra quyền, xác thực dữ liệu, gọi repository trong transaction phù hợp và trả kết quả/ lỗi có cấu trúc.

Nếu sau này xác nhận nhiều thiết bị dùng chung dữ liệu:
- Phải thiết kế backend/API, xác thực, phân quyền máy chủ, đồng bộ, xung đột và backup riêng.
- Không biến SQLite cục bộ thành hệ thống nhiều người dùng bằng cách chia sẻ trực tiếp file DB qua mạng.
- Việc chọn backend là `OPEN` cho đến khi người dùng chốt mô hình sử dụng.

## E6. Bảo mật

- Mật khẩu phải được băm bằng thuật toán phù hợp, có salt; không tự viết thuật toán mật mã.
- Không lưu mật khẩu rõ trong DB, file cấu hình hoặc log.
- Kiểm tra quyền tại tầng use case/repository, không chỉ ẩn nút UI.
- Dùng tham số hóa truy vấn SQL.
- Không ghi thông tin nhạy cảm vào log.
- Hạn chế quyền truy cập tài liệu/đính kèm.
- Khóa phiên khi đăng xuất; thời gian tự khóa cần người dùng xác nhận.
- Có chính sách backup bảo vệ dữ liệu.
- Không đưa dữ liệu thật vào prompt cho AI cục bộ nếu chưa được người dùng cho phép.
- Không gửi dữ liệu ra mạng ngoài nếu chưa được duyệt.

## E7. Hiệu năng và độ tin cậy

Các ngưỡng chính thức cần chốt sau khi biết cấu hình Lenovo và quy mô dữ liệu. Trong giai đoạn kiểm thử, đo:
- Thời gian khởi động ứng dụng.
- Thời gian mở danh sách 100/1.000/10.000 bản ghi dữ liệu giả.
- Thời gian tìm kiếm/lọc.
- Dung lượng DB và backup.
- Khả năng hoạt động khi thiết bị xoay màn hình, chuyển nền và mở lại.
- Khả năng phục hồi sau khi ứng dụng bị đóng đột ngột.
Không tuyên bố đạt hiệu năng nếu không có số đo thực tế.

---



## 2. Quy tắc điều phối AI cục bộ nguồn
# PHẦN F — KIẾN TRÚC VÀ QUY TRÌNH AI CỤC BỘ

## F1. Phân vai

- Người dùng: chủ dự án, quyết định nghiệp vụ, duyệt thay đổi phạm vi và nghiệm thu.
- Ollama/Qwen: trợ lý phân tích yêu cầu, giải thích lỗi, đề xuất kế hoạch; không có quyền tự ý thực thi lệnh nguy hiểm.
- OpenCode: tác nhân thực hiện thay đổi mã trong workspace được cho phép.
- VS Code: IDE, terminal, xem mã, test và theo dõi tiến độ.
- Git: checkpoint và truy vết thay đổi.

## F2. Không mặc định Ollama đã điều khiển OpenCode

Cài Ollama và OpenCode riêng lẻ không đồng nghĩa đã có cơ chế điều phối tự động. Cần kiểm thử thực tế:
1. Ollama server hoạt động.
2. Mô hình Qwen đã tải và phản hồi.
3. OpenCode được cấu hình đúng provider/endpoint/model.
4. OpenCode gửi prompt và nhận phản hồi từ mô hình cục bộ.
5. Xác minh log/endpoint/model thực sự được dùng.
6. Kiểm thử tác vụ nhỏ không sửa tệp.
7. Sau đó mới xem xét tự động hóa.

Nếu máy không đủ RAM/VRAM hoặc model phản hồi kém, báo cáo và đề xuất model nhỏ hơn/lớn hơn phù hợp; không tự tải hàng chục GB.

## F3. Rào chắn cho AI

- Workspace allowlist: chỉ được sửa trong thư mục dự án.
- Từ chối lệnh xóa hàng loạt, reset Git, sửa hệ thống hoặc truy cập thư mục ngoài dự án.
- Không tự cài package ngoài danh sách đã duyệt.
- Không tự truy cập mạng ngoài khi chưa được cho phép.
- Không tự thực hiện migration phá hủy.
- Không tự phát hành APK production.
- Mỗi task có giới hạn phạm vi tệp.
- Tối đa 3 vòng sửa cho cùng một lỗi; sau đó `BLOCKED`.
- Mọi lần chạy lệnh phải lưu lệnh, mã thoát và kết quả.
- Nếu công cụ không thể đảm bảo rào chắn, không bật chế độ tự động chạy lệnh.

## F4. Hai cửa sổ VS Code

Cửa sổ 1 — thực thi:
- Workspace và mã nguồn.
- Terminal.
- OpenCode.
- Test output.

Cửa sổ 2 — giám sát:
- `progress/DASHBOARD.md` hoặc dashboard đọc `progress/status.json`.
- Danh sách hoàn thành/đang làm/chờ/lỗi.
- Task ID hiện tại.
- Kết quả test gần nhất.
- Lỗi chưa xử lý.
- Nhiệm vụ tiếp theo.

Dashboard phải phản ánh dữ liệu trạng thái có cấu trúc, không chỉ là lời tóm tắt do AI tự viết. Giai đoạn đầu có thể dùng Markdown Preview; dashboard tự cập nhật chỉ triển khai sau khi quy trình trạng thái cơ bản hoạt động.

---



## 3. Cấu trúc module và quy tắc phụ thuộc đề xuất
- Presentation: widgets/screens/controllers/providers.
- Domain: entities, value objects, validators, use cases, repository interfaces.
- Data: SQLite datasource, DAO/query, repository implementations, mappers.
- Core: database, errors, security, theme, validators, utils.
- Shared: reusable widgets, layouts, dialogs.
- Features: authentication, dashboard, personnel, departments, positions, equipment, warehouses, inventory, assignments, maintenance, documents, reports, users, settings.
- Dependency direction: presentation → domain; data implements domain contracts; domain không import Flutter UI hoặc SQLite implementation.
- Không đặt business rules trong widget.
- Repository không được bỏ qua permission/use-case policy.
- Mọi transaction phải do service/use case có ownership rõ ràng điều khiển.

## 4. Security gates
1. Không lưu mật khẩu rõ; hash chuyên dụng có salt riêng.
2. Không log password, personal data không cần thiết, token, secret.
3. Deny-by-default; quyền kiểm tra ở use case.
4. Không mặc định mọi vai trò xem mọi hồ sơ.
5. Session persistence, lock timeout và secure storage chờ D-008/D-009.
6. Không upload dữ liệu nhân sự hoặc tài liệu nội bộ lên cloud AI.
7. Backup/restore cần kiểm tra tính toàn vẹn; encryption policy chưa chốt.
8. Audit log không được phép tự sửa/xóa qua UI thông thường.

## 5. Những phần chưa được khóa
- Provider/state management/router/database package.
- Password hashing algorithm và secure storage.
- Session timeout/auto-lock.
- Offline-only vs multi-device sync architecture.
- File attachment encryption/retention.
- Role/permission matrix và data scope.
