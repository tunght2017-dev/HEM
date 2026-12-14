# 04 - KIỂM TOÁN THIẾT KẾ CƠ SỞ DỮ LIỆU (DATABASE AUDIT)

- Trạng thái: PHÂN TÍCH HỒ SƠ (schema NOT_IMPLEMENTED/NOT_TESTED)
- Nguồn: `docs/MASTER_PLAN/03_DATABASE_DESIGN.md`, `docs/SPECIFICATIONS/03_DATABASE_IMPLEMENTATION_SPEC.md`, `docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` (E4).

## 1. SỰ KIỆN

### 1.1 Hai mô hình DB mâu thuẫn trong hồ sơ

| Hạng mục | MASTER_PLAN/03_DATABASE_DESIGN.md | MASTER_SPEC E4 + SPECIFICATIONS/03 | Ghi chú |
|---|---|---|---|
| Bảng quyền | `user_roles`, `role_permissions` (cả hai) | `role_permissions` + `users.role_id` (không có `user_roles`) | Mâu thuẫn cấu trúc |
| Tồn kho | `inventory_balances`, `inventory_transactions` | `inventory_documents`, `inventory_document_lines`, `stock_transactions` | Mâu thuẫn mô hình (balance+tx vs document+ledger) |
| Bàn giao/thu hồi | `assignments`, `assignment_details`, `returns`, `return_details` | `assignments`, `assignment_lines`, `stocktaking_sessions`, `stocktaking_lines` (không có returns/return_details riêng) | Mâu thuẫn mô hình thu hồi/kiểm kê |
| Kiểm kê | không nêu | `stocktaking_sessions`, `stocktaking_lines` | Thiếu trong 03 |
| Đính kèm | không nêu | `attachments` | Thiếu trong 03 |
| Bảng hệ thống | `audit_logs`, `app_settings` | `audit_logs`, `app_settings` | Đồng nhất |
| Danh sách bảng 03 | 17 tên (gồm user_roles, inventory_balances, inventory_transactions, assignment_details, returns, return_details) | 19 bảng (gồm inventory_documents, inventory_document_lines, stock_transactions, stocktaking_*, attachments, assignment_lines) | Không tương đương |

**Sự kiện xác minh:** `grep` cho thấy `inventory_balances`, `inventory_transactions`, `user_roles`, `assignment_details`, `return_details` chỉ xuất hiện trong `docs/MASTER_PLAN/03_DATABASE_DESIGN.md` (và không xuất hiện ở SPEC/MASTER_SPEC E4).

### 1.2 Các bảng được đề cập trong yêu cầu kiểm toán (đối chiếu)

| Bảng yêu cầu kiểm tra | Có trong SPEC 03/E4? | Có trong MASTER_PLAN/03? | Trạng thái mô tả |
|---|---:|---:|---|
| users | Có | Có | Có cột cơ bản |
| roles | Có | Có | Có |
| permissions | Có | Có | Có |
| role_permissions | Có | Có | Có |
| departments | Có | Có | Có |
| positions | Có | Có | Có |
| employees | Có | Có | Có |
| employee_history | Có | Có | Có |
| equipment_categories | Có | Có | Có |
| warehouses | Có | Có | Có |
| equipment | Có | Có | Có |
| inventory_documents | Có | Không | Mâu thuẫn |
| inventory_document_lines | Có | Không | Mâu thuẫn |
| stock_transactions | Có | Không (có inventory_transactions) | Mâu thuẫn tên/ngữ nghĩa |
| assignments | Có | Có | Có |
| assignment_lines | Có | Không (có assignment_details) | Mâu thuẫn tên |
| stocktaking_sessions | Có | Không | Thiếu ở 03 |
| stocktaking_lines | Có | Không | Thiếu ở 03 |
| maintenance_records | Có | Có | Có |
| attachments | Có | Không | Thiếu ở 03 |
| audit_logs | Có | Có | Có |
| app_settings | Có | Có | Có |

## 2. ĐÁNH GIÁ KỸ THUẬT (dựa trên SPEC 03/E4 - mô hình chi tiết hơn)

### 2.1 Khóa chính
- SỰ KIỆN: E4 dùng `TEXT PRIMARY KEY` cho hầu hết bảng; `role_permissions` dùng composite PK; `app_settings` dùng `key` PK.
- NHẬN ĐỊNH: Chưa chốt kiểu ID (UUID/ULID/snowflake). Cần quy ước sinh ID và định dạng.
- Rủi ro: trộn lẫn kiểu ID gây khó join/migration.

### 2.2 Khóa ngoại
- SỰ KIỆN: E4 mô tả FK bằng chữ (ví dụ "Khóa ngoại tới roles và permissions"), nhưng **không có DDL SQL** trong hồ sơ.
- NHẬN ĐỊNH: Chưa đủ để implement. Thiếu hành vi ON DELETE/ON UPDATE, thiếu FK cho nhiều cột (`created_by`, `updated_by`, `employee_id` nullable...).
- Cần quyết định: RESTRICT/SET NULL/CASCADE theo từng quan hệ.

### 2.3 Quan hệ
- users.role_id -> roles (E4) nhưng cũng có role_permissions; đồng thời 03 thêm user_roles => mẫu quan hệ role mâu thuẫn.
- inventory_documents -> warehouses; inventory_document_lines -> inventory_documents/equipment; stock_transactions -> documents/lines/warehouses/equipment.
- assignments.employee_id/department_id đều nullable (E4) — cho phép bàn giao cho cá nhân hoặc đơn vị? cần rule.
- maintenance_records.equipment_id FK bắt buộc.

### 2.4 Ràng buộc dữ liệu
- Có: `UNIQUE` cho code/username/document_code/asset_code; `CHECK(quantity > 0)` cho inventory_document_lines.
- Thiếu: CHECK trạng thái enum; CHECK quantity_delta != 0; CHECK returned qty <= issued qty (phải ở transaction logic + test); CHECK không âm cho tồn; CHECK serial uniqueness có điều kiện (NULL cho phép nhiều); ràng buộc date format.
- E4 ghi "không cho tồn âm" nhưng chưa có cơ chế DB (trigger/view/check/service).

### 2.5 Chỉ mục
- SỰ KIỆN: E4/SPEC 03 nêu "có index cho mã, tên và các cột lọc thường xuyên" nhưng không liệt kê index cụ thể.
- NHẬN ĐỊNH: NOT_IMPLEMENTED. Cần index tối thiểu: employees(employee_code, department_id, position_id, employment_status), equipment(asset_code, serial_number, category_id, asset_status), stock_transactions(equipment_id, warehouse_id, occurred_at), audit_logs(created_at, entity_type, entity_id), assignments(employee_id, status).

### 2.6 Giao dịch
- SỰ KIỆN: Nguồn yêu cầu transaction cho nhập/xuất/điều chuyển/bàn giao/thu hồi/kiểm kê (C6/C7/G1/H2 FLOW-006).
- NHẬN ĐỊNH: Đúng hướng. Nhưng chưa có đặc tả isolation/locking cho SQLite (WAL mode, busy_timeout, immediate/exclusive transaction).

### 2.7 Lịch sử thay đổi
- Có `employee_history`, `audit_logs`. Không có history cho equipment/assignment/inventory document.
- `audit_logs.before_json/after_json` có rủi ro chứa dữ liệu nhạy cảm nếu không mask.

### 2.8 Phân quyền
- RBAC đề xuất (roles/permissions/role_permissions). Chưa có permission matrix chính thức (Q-05 OPEN).
- Không có bảng cho data-scope theo đơn vị.

### 2.9 Migration
- NOT_IMPLEMENTED. SPEC 03 có checklist trước migration v1 nhưng không có SQL/DDL/versioning tool.
- Rủi ro: chạy migration trước khi D-001..D-003 chốt sẽ phải sửa schema.

### 2.10 Sao lưu / khôi phục / tính toàn vẹn
- Nguồn yêu cầu backup an toàn SQLite, có đính kèm (C14, FLOW-010). Chưa có thiết kế manifest/checksum/atomic restore.
- Cần `PRAGMA foreign_keys=ON`, `PRAGMA integrity_check`, backup nhất quán (online backup API / VACUUM INTO / checkpoint WAL).

## 3. CÁC VẤN ĐỀ CHÍNH

| ID | Mức | Vấn đề | Bằng chứng | Đề xuất |
|---|---|---|---|---|
| DB-01 | Cao | Hai mô hình DB mâu thuẫn (03 vs E4/SPEC03) | mục 1.1 | Chọn 1 mô hình canonical (đề xuất E4/SPEC03 vì chi tiết hơn) và loại bỏ/đánh dấu 03 là nháp; NEED_USER_CONFIRMATION |
| DB-02 | Cao | Không có DDL SQL, FK actions, index cụ thể | E4 chỉ mô tả text | Soạn DDL sau khi chốt D-001..D-003 |
| DB-03 | Cao | Mô hình thu hồi/kiểm kê không thống nhất | returns/return_details vs assignment_lines status vs stocktaking tables | Chốt 1 pattern |
| DB-04 | Trung bình | Thiếu enum/status list chính thức | C3/C5/C9 đều "cần duyệt" | Lập danh mục enum |
| DB-05 | Trung bình | Quy tắc tồn âm/tồn khả dụng chưa ánh xạ thành constraint | G1, C6 | Thiết kế ledger invariant + test |
| DB-06 | Trung bình | Audit/before_json có thể chứa dữ liệu nhạy cảm | C13 | Quy định masking/redaction |
| DB-07 | Thấp | Thiếu quy ước timezone/ID format | E4 chỉ nói TEXT ISO-8601 | Chốt quy ước |

## 4. ĐỀ XUẤT

- Dùng `SPECIFICATIONS/03_DATABASE_IMPLEMENTATION_SPEC.md` + E4 làm cơ sở, sửa `MASTER_PLAN/03` cho khớp hoặc đánh dấu superseded (cần phê duyệt).
- Không tạo migration trước khi D-001/D-002/D-003/D-008/D-009 được xác nhận.
- Viết DDL + ERD + data dictionary + migration test plan như một task riêng sau quyết định.
