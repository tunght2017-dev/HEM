# 05 - KIỂM TRA SỔ QUYẾT ĐỊNH (DECISION REGISTER REVIEW)

- Trạng thái: OBSERVED + PHÂN TÍCH
- Nguyên tắc: **Không tự chuyển OPEN sang APPROVED.**

## 1. SỰ KIỆN - Trạng thái hiện tại trong hồ sơ

Nguồn: `docs/MASTER_PLAN/09_DECISION_LOG.md`, `docs/CONTROL/01_DECISION_REGISTER_AND_SOURCE_QUESTIONS.md`, `docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` (Phần L).

| ID | Chủ đề (theo hồ sơ) | Trạng thái trong hồ sơ | Cần xác nhận người dùng? |
|---|---|---|---|
| D-001 | Một hay nhiều thiết bị dùng chung dữ liệu | OPEN | CÓ |
| D-002 | Một kho hay nhiều kho | OPEN | CÓ |
| D-003 | Quản lý thiết bị cá thể theo serial hay theo số lượng | OPEN | CÓ |
| D-004 | Có lưu ảnh nhân viên/thiết bị hay không | OPEN | CÓ |
| D-005 | Có nhập dữ liệu ban đầu từ Excel hay không | OPEN | CÓ |
| D-006 | Có in biên bản bàn giao hay không và mẫu nào | OPEN | CÓ |
| D-007 | Chính sách backup, vị trí lưu và số bản giữ | OPEN | CÓ |
| D-008 | Chính sách khóa ứng dụng và thời hạn phiên | OPEN | CÓ |
| D-009 | Công nghệ bảo mật và secure storage tương thích Android | OPEN | CÓ |
| D-010 | Flutter/Dart và khả năng build APK trực tiếp trên Termux | OPEN | CÓ |

Các câu hỏi mở rộng Q-01..Q-20 cũng được CONTROL/01 liệt kê là OPEN (ánh xạ tới D-001..D-010 và các chủ đề HR/EQ/INV/REP/UI).

## 2. PHÂN TÍCH TỪNG QUYẾT ĐỊNH

### D-001 — Một thiết bị hay nhiều thiết bị dùng chung dữ liệu
- **Nội dung hiện tại:** OPEN. Nguồn MD (L1, B4) cảnh báo SQLite cục bộ không tự đồng bộ; nhiều người dùng là OPEN.
- **Phương án:** (A) Một thiết bị, SQLite local-only. (B) Nhiều thiết bị, cần backend/sync.
- **Ưu/nhược:** (A) đơn giản, phù hợp offline-first, rủi ro thấp. (B) đáp ứng đa người dùng nhưng cần server, auth, conflict resolution, backup tập trung — vượt phạm vi hiện có.
- **Tác động:** Kiến trúc (có/không backend), DB (không dùng file DB chia sẻ mạng), bảo mật, backup, test đồng bộ.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-002 — Một kho hay nhiều kho
- **Nội dung:** OPEN (Q-10). DB logic có `warehouses` và `inventory_documents.warehouse_id`.
- **Phương án:** (A) 1 kho cố định. (B) Nhiều kho + chuyển kho.
- **Ưu/nhược:** (A) giảm phức tạp UI/ledger. (B) đúng thực tế nếu có nhiều vị trí; cần kiểm soát tồn theo kho.
- **Tác động:** Schema (`warehouses`, FK), luồng nhập/xuất/điều chuyển/kiểm kê, báo cáo tồn theo kho, test.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-003 — Theo serial cá thể hay theo số lượng
- **Nội dung:** OPEN. MD E4 có `serial_number` nullable và `quantity` numeric; C5/C6 nêu cả hai hướng.
- **Phương án:** (A) Theo cá thể/serial. (B) Theo số lượng. (C) Kết hợp (item có `tracking_mode`).
- **Ưu/nhược:** (A) chuẩn tài sản cố định nhưng nặng nhập liệu. (B) phù hợp vật tư tiêu hao. (C) linh hoạt nhưng phức tạp nhất (schema, validation, assignment, stocktaking).
- **Tác động:** Schema equipment/assignment_lines/inventory lines, ràng buộc uniqueness serial, luồng cấp phát/thu hồi/kiểm kê, test.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-004 — Có lưu ảnh nhân viên/thiết bị không
- **Nội dung:** OPEN. `employees.photo_path` và `equipment.photo_path` xuất hiện trong MD E4; bảng `attachments` cũng có.
- **Phương án:** (A) Không lưu ảnh giai đoạn đầu. (B) Có ảnh/đính kèm với giới hạn loại/dung lượng.
- **Ưu/nhược:** (A) giảm rủi ro privacy/dung lượng. (B) tiện nghiệp vụ nhưng cần storage service, quyền xem, backup/restore file.
- **Tác động:** Schema attachments/photo fields, UI picker, backup bao gồm file, privacy/quyền.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-005 — Có nhập dữ liệu ban đầu từ Excel không
- **Nội dung:** OPEN (Q-17).
- **Phương án:** (A) Chỉ nhập tay. (B) Có import Excel (template + mapping + validation + rollback).
- **Ưu/nhược:** (A) an toàn, ít lỗi. (B) nhanh khi có dữ liệu sẵn nhưng cần thiết kế mapping/validation.
- **Tác động:** Module import, test dữ liệu bẩn, quyền import, audit log.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-006 — Có mẫu biên bản bàn giao để in không
- **Nội dung:** OPEN (Q-13, Q-14).
- **Phương án:** (A) Không in, chỉ xem/lưu. (B) Có mẫu PDF/print.
- **Ưu/nhược:** (A) đơn giản. (B) cần mẫu, font tiếng Việt, bố cục, test in.
- **Tác động:** Module DOC/REP/ASG, template, export PDF.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-007 — Lưu bản sao lưu ở đâu và giữ trong bao lâu
- **Nội dung:** OPEN. SPEC 07 có tiêu chí backup nhưng không chốt chính sách.
- **Phương án:** (A) Thủ công, lưu local do người dùng chọn. (B) Tự động + rotation N bản.
- **Ưu/nhược:** (A) đơn giản, minh bạch. (B) giảm rủi ro quên backup nhưng cần scheduler/quyền storage.
- **Tác động:** BackupService, UI, dung lượng, khôi phục, test.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-008 — Có khóa ứng dụng và thời gian hết phiên không
- **Nội dung:** OPEN. Nguồn có AUTH login/logout nhưng chưa chốt timeout/lock.
- **Phương án:** (A) Chỉ đăng nhập/đăng xuất thủ công. (B) Có timeout/lock màn hình + PIN/biometric (nếu dùng).
- **Ưu/nhược:** (A) ít ma sát. (B) tăng bảo mật nhưng phụ thuộc nền tảng/plugin.
- **Tác động:** Auth/session, secure storage, UX, test.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-009 — Cách lưu mật khẩu và bảo vệ thông tin
- **Nội dung:** OPEN. Nguyên tắc nguồn: không lưu mật khẩu rõ, dùng hash có salt (E6). Chưa chốt thuật toán/cơ chế secure storage.
- **Phương án:** (A) Hash mạnh trong DB (Argon2/bcrypt/scrypt/PBKDF2 tùy thư viện hỗ trợ ARM64/Flutter). (B) Kèm secure storage cho token/session.
- **Ưu/nhược:** phụ thuộc stack được chọn (D-010). Không được tự chế crypto.
- **Tác động:** Auth service, dependency, migration, test bảo mật.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION.

### D-010 — Tính khả thi Flutter/Dart và tạo APK trên Termux ARM64
- **Nội dung:** OPEN. SPEC 02 nêu rủi ro; thực tế máy chưa có Flutter/Dart/Android SDK cmdline.
- **Phương án:** (A) Flutter trên Termux ARM64 (chưa chứng minh). (B) Build Flutter trên CI x86_64 (GitHub Actions/PC) còn dev trên máy. (C) Đổi stack sang Kotlin/Gradle native Android (phù hợp toolchain Java/Gradle đã có; nhưng mâu thuẫn với quyết định kiến trúc Flutter trong hồ sơ). (D) Hybrid.
- **Ưu/nhược:** xem báo cáo 07.
- **Tác động:** Toàn bộ kiến trúc, codebase, CI, test, packaging, thời gian.
- **Trạng thái:** OPEN / NEED_USER_CONFIRMATION. **Đây là quyết định chặn P00-P15 theo lộ trình hiện tại.**

## 3. QUYẾT ĐỊNH CẦN CHỦ DỰ ÁN XÁC NHẬN (tối thiểu để chặn/không chặn)

- **Chặn ngay trước khi thiết kế/DB/code:** D-001, D-002, D-003, D-008, D-009, D-010.
- **Chặn trước module tương ứng:** D-004 (DOC/ảnh), D-005 (import), D-006 (print/PDF), D-007 (backup policy).

## 4. ĐỀ XUẤT

- Tổ chức một phiên chốt quyết định theo thứ tự: D-010 -> D-001 -> D-009/D-008 -> D-002/D-003 -> D-004/D-005/D-006/D-007.
- Mỗi quyết định ghi theo mẫu CONTROL/01 mục 3 (ngày, lựa chọn nguyên văn, phạm vi, người xác nhận, tài liệu/schema/task/test bị ảnh hưởng).
