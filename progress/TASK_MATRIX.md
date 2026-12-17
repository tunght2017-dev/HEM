# HEM source task matrix

**Source:** `HEM_TECHNICAL_SUPPLEMENT_V1.zip` → `docs/EXECUTION/01_TASK_CATALOG_112_TASKS.md`, matching DOCX task cards, and archived `progress/status.json`.
**Snapshot:** 2026-12-17. This generated matrix preserves source IDs, names, dependencies and baseline status; it does not mark tasks accepted.

## Source integrity and status

- Catalog: 112 unique IDs; DOCX: 112 unique task cards; archived status JSON: 112 unique IDs, all `NOT_STARTED`.
- Each card contains its objective, prerequisites, allowed files, steps, required tests, acceptance criteria, and stop conditions. The `Source card` reference below points to that exact card instead of copying its allowlist (the DOCX text extraction splits some paths into individual characters).
- PWA implementation commits are tracked separately; they do not satisfy Flutter task cards that require repositories, SQLite, permissions, or Flutter screens.
- `HR-007` references `ORG-005`, but no `ORG-005` card exists. Preserve this discrepancy; do not invent a task or silently rewrite the dependency.
- `Source status` is the archived status. `Current gate` is this audit’s execution assessment. `BLOCKED` is not a failure and does not change source status. `APPROVED` remains owner-only.

## Phase gates

| Phase | Requirement mapping | Current gate | Blocker/evidence |
|---|---|---|---|
| ENV | Infrastructure | BLOCKED | Source cards target a Windows/owner-device environment; the current agent is Linux and is not the owner device. |
| PROJ | Infrastructure | BLOCKED | Flutter SDK is absent; the assigned branch is PWA and the source histories have no common ancestor. |
| CORE | Infrastructure | BLOCKED | Depends on the Flutter project skeleton and unavailable Flutter toolchain. |
| DB | Infrastructure / data model | BLOCKED | D-001–D-003 and schema decisions remain open; no migration is authorized. |
| AUTH | AUTH-FR-001–004 | BLOCKED | DB foundation and D-008/D-009, Q-04/Q-05 are unresolved. |
| HR | HR-FR-001–006 | BLOCKED | Flutter repository/auth foundation and Q-06/Q-07 employee decisions are unresolved. |
| ORG | ORG-FR-001–003 | BLOCKED | DB foundation is absent on this branch; HR-007 also cites nonexistent source prerequisite ORG-005. |
| EQ | EQ-FR-001–005 | BLOCKED | D-003/Q-08 tracking mode remains open; DB foundation is unavailable. |
| INV | INV-FR-001–006; STK-FR-001–004 | BLOCKED | D-002/D-003 and Q-10–Q-12 remain open; no approved ledger schema. |
| ASG | ASG-FR-001–003 | BLOCKED | HR/EQ/INV prerequisites and handover/approval rules are unresolved. |
| MNT | MNT-FR-001–004 | BLOCKED | Equipment and assignment prerequisites are not implemented on this branch. |
| DOC | C10 DOC | BLOCKED | D-004/Q-15 attachment policy is open. |
| REP | C11 REP | BLOCKED | Report scope, permissions, formats, and Q-14 are unresolved. |
| BKP | C14 BKP | BLOCKED | D-007/Q-16 backup policy is open; restore must not touch real data. |
| AUD | C13 AUDIT | BLOCKED | Authorization, audit retention, and schema boundaries are unresolved. |
| UI | UI requirements | BLOCKED | ERP Flutter screens/toolchain are unavailable on the assigned branch. |
| QA | QA requirements | BLOCKED | ERP modules and their Flutter/database test subjects are not present on the assigned branch. |
| REL | Release requirements | BLOCKED | Flutter/Android toolchain is absent and signing/release approval is not available. |
| AI | Development tooling | DEFERRED | The source explicitly defers AI automation until manual implementation is stable; no such task is authorized here. |

## Original task rows

| Task ID | Original task name | Source prerequisite | Requirement/module | Source card (scope, files, tests, acceptance) | Source status | Current gate | Commit/evidence |
|---|---|---|---|---|---|---|---|
| `ENV-001` | Ghi nhận Windows và kiến trúc máy | Được phép chạy PowerShell; không cần quyền quản trị. | Infrastructure | DOCX card `ENV-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-002` | Kiểm tra dung lượng ổ đĩa | ENV-001 đạt. | Infrastructure | DOCX card `ENV-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-003` | Kiểm tra Git | PowerShell hoạt động. | Infrastructure | DOCX card `ENV-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-004` | Kiểm tra VS Code | VS Code có thể đã được cài. | Infrastructure | DOCX card `ENV-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-005` | Kiểm tra Flutter và Dart | Không cài mới trong task này. | Infrastructure | DOCX card `ENV-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-006` | Kiểm tra Android toolchain | ENV-005 đã ghi nhận. | Infrastructure | DOCX card `ENV-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-007` | Kiểm tra Java/JDK | PowerShell hoạt động. | Infrastructure | DOCX card `ENV-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-008` | Kiểm tra Ollama và Qwen | Không đưa dữ liệu dự án thật vào mô hình. | Infrastructure | DOCX card `ENV-008` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-009` | Kiểm tra OpenCode | Ollama đã được kiểm tra hoặc ghi nhận chưa có. | Infrastructure | DOCX card `ENV-009` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ENV-010` | Kiểm tra kết nối OpenCode–Ollama | ENV-008 và ENV-009 đã ghi nhận. | Infrastructure | DOCX card `ENV-010` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `PROJ-001` | Chốt vị trí workspace riêng | ENV-001 đến ENV-004 đạt; người dùng xác nhận đường dẫn workspace. | Infrastructure | DOCX card `PROJ-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `PROJ-002` | Tạo thư mục gốc và Git | PROJ-001 được duyệt. | Infrastructure | DOCX card `PROJ-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `PROJ-003` | Tạo Flutter skeleton | PROJ-002 đạt; Flutter đã được xác minh. | Infrastructure | DOCX card `PROJ-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `PROJ-004` | Tạo cấu trúc thư mục chuẩn | PROJ-003 đạt. | Infrastructure | DOCX card `PROJ-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `PROJ-005` | Tạo bộ tài liệu điều khiển ban đầu | PROJ-004 đạt. | Infrastructure | DOCX card `PROJ-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `PROJ-006` | Tạo smoke test đầu tiên | PROJ-003 đến PROJ-005 đạt. | Infrastructure | DOCX card `PROJ-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-001` | Thiết lập theme và design tokens | PROJ-006 đạt. | Infrastructure | DOCX card `CORE-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-002` | Tạo widget trạng thái dùng chung | CORE-001 đạt. | Infrastructure | DOCX card `CORE-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-003` | Tạo dialog xác nhận và thông báo | CORE-001 đạt. | Infrastructure | DOCX card `CORE-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-004` | Tạo layout điện thoại | CORE-001 đến CORE-003 đạt. | Infrastructure | DOCX card `CORE-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-005` | Tạo layout máy tính bảng | CORE-004 đạt. | Infrastructure | DOCX card `CORE-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-006` | Tạo router | CORE-004 và CORE-005 đạt. | Infrastructure | DOCX card `CORE-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-007` | Tạo xử lý lỗi chung | CORE-001 đạt. | Infrastructure | DOCX card `CORE-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `CORE-008` | Tạo dashboard khung | CORE-004 đến CORE-006 đạt. | Infrastructure | DOCX card `CORE-008` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-001` | Chốt schema và từ điển dữ liệu | Đặc tả nghiệp vụ đã được duyệt; không còn mâu thuẫn quan hệ. | Infrastructure / data model | DOCX card `DB-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-002` | Chọn package SQLite và khóa phiên bản | DB-001 đạt; có Internet chỉ để tra package nếu được phép. | Infrastructure / data model | DOCX card `DB-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-003` | Tạo database provider và mở database | DB-002 đạt. | Infrastructure / data model | DOCX card `DB-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-004` | Tạo migration version 1 | DB-003 đạt; DB-001 đã chốt. | Infrastructure / data model | DOCX card `DB-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-005` | Tạo migration test và nâng cấp | DB-004 đạt. | Infrastructure / data model | DOCX card `DB-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-006` | Tạo model và mapper nền tảng | DB-004 đạt. | Infrastructure / data model | DOCX card `DB-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-007` | Tạo repository base và transaction helper | DB-004 đạt. | Infrastructure / data model | DOCX card `DB-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DB-008` | Tạo database integrity tests | DB-004 đến DB-007 đạt. | Infrastructure / data model | DOCX card `DB-008` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-001` | Thiết kế permission matrix | DB-001 đạt. | AUTH-FR-001–004 | DOCX card `AUTH-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-002` | Xây dựng dịch vụ băm mật khẩu | DB-004 đạt; thuật toán được chọn và có package/hệ điều hành tương thích. | AUTH-FR-001–004 | DOCX card `AUTH-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-003` | Tạo auth repository | AUTH-002 đạt. | AUTH-FR-001–004 | DOCX card `AUTH-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-004` | Tạo màn hình đăng nhập | AUTH-003 đạt; CORE-006 đạt. | AUTH-FR-001–004 | DOCX card `AUTH-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-005` | Tạo session và logout | AUTH-004 đạt. | AUTH-FR-001–004 | DOCX card `AUTH-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-006` | Thực thi quyền tại use case | AUTH-001 và AUTH-005 đạt. | AUTH-FR-001–004 | DOCX card `AUTH-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUTH-007` | Quản lý tài khoản và vai trò | AUTH-001 đến AUTH-006 đạt. | AUTH-FR-001–004 | DOCX card `AUTH-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-001` | Tạo personnel repository | DB-004, DB-006, AUTH-006 đạt. | HR-FR-001–006 | DOCX card `HR-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-002` | Tạo validation hồ sơ | HR-001 đạt. | HR-FR-001–006 | DOCX card `HR-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-003` | Tạo màn hình danh sách nhân sự | HR-001 và CORE-002 đạt. | HR-FR-001–006 | DOCX card `HR-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-004` | Tạo form thêm/sửa nhân sự | HR-002 đạt. | HR-FR-001–006 | DOCX card `HR-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-005` | Tạo chi tiết hồ sơ | HR-001 và HR-006 đạt. | HR-FR-001–006 | DOCX card `HR-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-006` | Ghi lịch sử thay đổi hồ sơ | HR-001 đạt. | HR-FR-001–006 | DOCX card `HR-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-007` | Điều chuyển nhân sự | HR-006, ORG-001/ORG-005 sẽ phải đạt trước khi nghiệm thu đầy đủ. | HR-FR-001–006 | DOCX card `HR-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `HR-008` | Xuất danh sách nhân sự có phân quyền | HR-003 đạt; module báo cáo/export được duyệt. | HR-FR-001–006 | DOCX card `HR-008` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ORG-001` | Repository đơn vị | DB-004 đạt. | ORG-FR-001–003 | DOCX card `ORG-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ORG-002` | Màn hình đơn vị | ORG-001 đạt. | ORG-FR-001–003 | DOCX card `ORG-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ORG-003` | Repository chức vụ | DB-004 đạt. | ORG-FR-001–003 | DOCX card `ORG-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ORG-004` | Màn hình chức vụ và tích hợp form nhân sự | ORG-003 và HR-004 đạt. | ORG-FR-001–003 | DOCX card `ORG-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `EQ-001` | Danh mục nhóm thiết bị | DB-004 đạt. | EQ-FR-001–005 | DOCX card `EQ-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `EQ-002` | Chốt chế độ theo dõi từng chiếc hoặc số lượng | DB-001 đạt. | EQ-FR-001–005 | DOCX card `EQ-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `EQ-003` | Equipment repository | EQ-001, EQ-002, DB-004 đạt. | EQ-FR-001–005 | DOCX card `EQ-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `EQ-004` | Form thêm/sửa thiết bị | EQ-003 đạt. | EQ-FR-001–005 | DOCX card `EQ-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `EQ-005` | Danh sách và chi tiết thiết bị | EQ-003 đạt. | EQ-FR-001–005 | DOCX card `EQ-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-001` | Warehouse repository và màn hình kho | DB-004 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-002` | Inventory ledger service | EQ-002, DB-004 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-003` | Phiếu nhập kho dạng nháp | INV-001, EQ-003 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-004` | Ghi sổ phiếu nhập | INV-002, INV-003 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-005` | Phiếu xuất kho dạng nháp | INV-002 và INV-003 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-006` | Ghi sổ phiếu xuất | INV-004, INV-005 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-007` | Điều chuyển giữa kho | INV-006 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-008` | Kiểm kê và điều chỉnh | INV-002 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-008` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `INV-009` | Màn hình tồn kho và lịch sử | INV-002 đến INV-008 đạt. | INV-FR-001–006; STK-FR-001–004 | DOCX card `INV-009` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ASG-001` | Assignment repository và biểu mẫu nháp | HR-001, EQ-003, INV-002 đạt. | ASG-FR-001–003 | DOCX card `ASG-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ASG-002` | Xác nhận cấp phát | ASG-001, INV-006 đạt. | ASG-FR-001–003 | DOCX card `ASG-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ASG-003` | Thu hồi thiết bị | ASG-002 đạt. | ASG-FR-001–003 | DOCX card `ASG-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `ASG-004` | Lịch sử cấp phát theo người và thiết bị | ASG-001 đến ASG-003 đạt. | ASG-FR-001–003 | DOCX card `ASG-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `MNT-001` | Maintenance repository | EQ-003, DB-004 đạt. | MNT-FR-001–004 | DOCX card `MNT-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `MNT-002` | Tạo và cập nhật hồ sơ bảo trì | MNT-001 đạt. | MNT-FR-001–004 | DOCX card `MNT-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `MNT-003` | Khóa cấp phát khi thiết bị sửa chữa | MNT-002 và ASG-002 đạt. | MNT-FR-001–004 | DOCX card `MNT-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `MNT-004` | Báo cáo bảo trì | MNT-001 đạt. | MNT-FR-001–004 | DOCX card `MNT-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DOC-001` | Thiết kế file storage service | DB-001 đạt. | C10 DOC | DOCX card `DOC-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `DOC-002` | Màn hình đính kèm tài liệu | DOC-001 đạt. | C10 DOC | DOCX card `DOC-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REP-001` | Report query service | Các module dữ liệu tương ứng đạt. | C11 REP | DOCX card `REP-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REP-002` | Màn hình báo cáo và bộ lọc | REP-001 đạt. | C11 REP | DOCX card `REP-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REP-003` | Xuất Excel | REP-001 và REP-002 đạt; package được duyệt. | C11 REP | DOCX card `REP-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REP-004` | Xuất PDF | REP-001 và REP-002 đạt; package được duyệt. | C11 REP | DOCX card `REP-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REP-005` | Kiểm thử quyền và độ chính xác báo cáo | REP-003 và REP-004 đạt. | C11 REP | DOCX card `REP-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `BKP-001` | Thiết kế định dạng backup | DB-004 và DOC-001 đạt. | C14 BKP | DOCX card `BKP-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `BKP-002` | Tạo backup service | BKP-001 đạt. | C14 BKP | DOCX card `BKP-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `BKP-003` | Kiểm tra backup | BKP-002 đạt. | C14 BKP | DOCX card `BKP-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `BKP-004` | Phục hồi vào vùng tạm | BKP-003 đạt. | C14 BKP | DOCX card `BKP-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `BKP-005` | Giao diện backup/restore | BKP-002 đến BKP-004 đạt. | C14 BKP | DOCX card `BKP-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AUD-001` | Audit log service | DB-004 đạt. | C13 AUDIT | DOCX card `AUD-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `UI-001` | Kiểm thử toàn bộ màn hình điện thoại | Các màn hình chức năng đã có. | UI requirements | DOCX card `UI-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `UI-002` | Kiểm thử tablet và landscape | UI-001 đạt. | UI requirements | DOCX card `UI-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `UI-003` | Kiểm tra khả năng truy cập cơ bản | UI-001, UI-002 đạt. | UI requirements | DOCX card `UI-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `UI-004` | Kiểm tra tiếng Việt và định dạng | Các module chức năng đạt. | UI requirements | DOCX card `UI-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-001` | Tạo bộ dữ liệu kiểm thử tổng hợp | Các schema ổn định. | QA requirements | DOCX card `QA-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-002` | Kiểm thử luồng nghiệp vụ đầu-cuối | Các module HR, EQ, INV, ASG đạt. | QA requirements | DOCX card `QA-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-003` | Kiểm thử phân quyền tổng thể | AUTH và tất cả use case đạt. | QA requirements | DOCX card `QA-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-004` | Kiểm thử ngoại tuyến và khởi động lại | Các chức năng chính đạt. | QA requirements | DOCX card `QA-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-005` | Kiểm thử dữ liệu lớn và hiệu năng | Các truy vấn chính đạt. | QA requirements | DOCX card `QA-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-006` | Kiểm thử backup/restore sau luồng thực | BKP và nghiệp vụ đạt. | QA requirements | DOCX card `QA-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `QA-007` | Kiểm thử hồi quy toàn bộ | QA-001 đến QA-006 đạt. | QA requirements | DOCX card `QA-007` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REL-001` | Chốt phiên bản và changelog | QA-007 đạt. | Release requirements | DOCX card `REL-001` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REL-002` | Kiểm tra cấu hình Android release | REL-001 đạt; thông tin ký phát hành được người dùng cung cấp/duyệt. | Release requirements | DOCX card `REL-002` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REL-003` | Build APK debug và smoke test | REL-002 đạt. | Release requirements | DOCX card `REL-003` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REL-004` | Build APK release | REL-003 đạt; signing config được xác nhận. | Release requirements | DOCX card `REL-004` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REL-005` | Kiểm thử nâng cấp và bảo toàn dữ liệu | Có hai bản app thử nghiệm và backup. | Release requirements | DOCX card `REL-005` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `REL-006` | Đóng gói bàn giao | REL-004 và REL-005 đạt. | Release requirements | DOCX card `REL-006` | `NOT_STARTED` | `BLOCKED` | None; task card not executed |
| `AI-001` | Chuẩn hóa định dạng status.json | PROJ-005 đạt. | Development tooling | DOCX card `AI-001` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-002` | Tạo script kiểm tra status | AI-001 đạt. | Development tooling | DOCX card `AI-002` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-003` | Tạo dashboard từ status.json | AI-002 đạt. | Development tooling | DOCX card `AI-003` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-004` | Tạo task runner có chế độ dry-run | AI-001 đến AI-003 đạt. | Development tooling | DOCX card `AI-004` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-005` | Tạo báo cáo kết quả task | AI-004 đạt. | Development tooling | DOCX card `AI-005` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-006` | Thử điều phối OpenCode có xác nhận | AI-005 đạt; OpenCode local provider được xác minh. | Development tooling | DOCX card `AI-006` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-007` | Thêm vòng sửa lỗi giới hạn | AI-006 đạt và đã chạy thử thủ công ổn định. | Development tooling | DOCX card `AI-007` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-008` | Bảo vệ phạm vi workspace | AI-006 đạt. | Development tooling | DOCX card `AI-008` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |
| `AI-009` | Bảng tiến độ hai cửa sổ | AI-003 đạt. | Development tooling | DOCX card `AI-009` | `NOT_STARTED` | `DEFERRED` | None; task card not executed |

## Separate owner-directed PWA work

| Work item | Evidence | State |
|---|---|---|
| Service Worker cache isolation/offline fallback | `service-worker.js`, `tests/service-worker.test.js`; commit `4a9a3f3` | TESTED (5 Node tests) |
| Personnel edit | `index.html`, `tests/personnel.test.js`; commit `fbdf862` | TESTED in PWA; not Flutter HR-004 acceptance |
| Personnel search | `index.html`, `tests/personnel.test.js`; commit `ed34489` | TESTED in PWA; not full permission-scoped HR-001/SEARCH acceptance |
| Personnel sorting | `index.html`, `tests/personnel.test.js`; commit `f198f62` | TESTED in PWA; does not satisfy Flutter task cards |

Latest recorded branch test: `node --test tests/*.test.js`, 16/16 passed locally. Latest checked Actions run `50024086255` is `action_required` with zero jobs. No task above is marked `APPROVED`.
