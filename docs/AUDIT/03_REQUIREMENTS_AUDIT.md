# 03 - KIỂM TOÁN YÊU CẦU NGHIỆP VỤ (REQUIREMENTS AUDIT)

- Trạng thái: PHÂN TÍCH DỰA TRÊN HỒ SƠ (không phải nghiệm thu)
- Nguồn chính: `docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` (Phần B,C,D,G,H,L), `docs/MASTER_PLAN/01_PRODUCT_SPECIFICATION.md`, `docs/MASTER_PLAN/05_UI_UX_SPECIFICATION.md`, `docs/SPECIFICATIONS/04_UI_SCREEN_AND_INTERACTION_SPEC.md`, `docs/SPECIFICATIONS/05_BUSINESS_RULES_AND_END_TO_END_FLOWS.md`, `docs/SPECIFICATIONS/07_TEST_CASES_EVIDENCE_AND_ACCEPTANCE.md`.

## 1. Phương pháp
Với từng nhóm: nêu vị trí mô tả, mức đủ rõ để triển khai, điều kiện đầu vào, quy tắc nghiệp vụ, dữ liệu cần lưu, tình huống lỗi, tiêu chí kiểm thử/nghiệm thu, điểm thiếu. Nhãn dùng: OPEN / NEED_USER_CONFIRMATION / NOT_TESTED / NOT_IMPLEMENTED.

## 2. Kết quả theo nhóm

### 2.1 Quản lý nhân viên
- **Mô tả ở đâu:** MD C3 (HR-FR-001..006), B1; SPEC 05; MASTER_PLAN/01; UI UI-HR-LIST/FORM/DETAIL.
- **Đủ rõ để triển khai?** Trung bình. Có danh sách trường đề xuất và quy tắc cơ bản, nhưng chưa chốt trường bắt buộc/chính sách nhạy cảm.
- **Điều kiện đầu vào:** D-001, D-009/D-008 (auth/role), Q-06/Q-07 (trường/trạng thái), schema chốt.
- **Quy tắc nghiệp vụ:** mã nhân viên duy nhất; không xóa cứng khi có lịch sử; cảnh báo thiết bị đang bàn giao trước nghỉ việc; lịch sử thay đổi; phân quyền xem trường nhạy cảm.
- **Dữ liệu:** employees, employee_history, attachments (nếu D-004).
- **Tình huống lỗi:** trùng mã, trường bắt buộc trống, ngày không hợp lệ, đơn vị/chức vụ không hoạt động, xung đột cập nhật đồng thời.
- **Kiểm thử/ nghiệm thu:** FLOW-001 (MD H2); unit validator/repo; widget form/list; integration. NOT_TESTED.
- **Điểm thiếu:** danh sách trạng thái chính thức; trường nhạy cảm/bắt buộc; quy tắc mã NV; xử lý xung đột phiên bản; quyền xem theo đơn vị.

### 2.2 Phòng ban
- **Mô tả:** C4 ORG-FR-001, UI-ORG-LIST/FORM.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** Q-05/Q-10 (cấu trúc tổ chức), D-002 ảnh hưởng gián tiếp.
- **Quy tắc:** mã duy nhất; chặn vòng lặp parent; không xóa khi đang tham chiếu; ngừng hoạt động.
- **Dữ liệu:** departments.
- **Lỗi:** vòng lặp cây, trùng mã, xóa khi có nhân sự tham chiếu.
- **Kiểm thử:** ORG-004/ORG-007 trong MD; unit tree validation. NOT_TESTED.
- **Thiếu:** có đa cấp hay không; quy tắc chuyển nhân sự khi ngừng phòng ban.

### 2.3 Chức vụ
- **Mô tả:** C4 ORG-FR-002.
- **Đủ rõ?** Cơ bản.
- **Đầu vào:** danh mục chức vụ thực tế (Q-05 liên quan).
- **Quy tắc:** không xóa cứng khi đã dùng; mã duy nhất.
- **Dữ liệu:** positions.
- **Lỗi:** trùng mã, xóa khi tham chiếu.
- **Kiểm thử:** CRUD + ràng buộc tham chiếu. NOT_TESTED.
- **Thiếu:** phân cấp chức vụ có cần không (OPEN).

### 2.4 Lịch sử nhân sự
- **Mô tả:** C3 HR-FR-006, C4 ORG-FR-003, bảng employee_history.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** danh sách loại thay đổi, trạng thái nhân sự (Q-07).
- **Quy tắc:** không ghi đè lịch sử; lưu before/after hoặc old/new JSON; có effective_date, reason.
- **Dữ liệu:** employee_history.
- **Lỗi:** thiếu effective_date, ngày không hợp lệ, sửa lịch sử cũ.
- **Kiểm thử:** FLOW-001 có cập nhật/lịch sử; cần test riêng history append-only. NOT_TESTED.
- **Thiếu:** schema chuẩn cho change_type; chính sách lưu giá trị nhạy cảm trong history.

### 2.5 Danh mục thiết bị
- **Mô tả:** C5 EQ-FR-001..005.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** D-003, D-004, Q-08/Q-09.
- **Quy tắc:** mã tài sản duy nhất; phân biệt condition_status và asset_status; không bắt buộc serial/giá với mọi loại.
- **Dữ liệu:** equipment_categories, equipment, attachments.
- **Lỗi:** trùng mã/serial, thiếu tên, trạng thái không hợp lệ, xóa nhóm đang tham chiếu.
- **Kiểm thử:** EQ tests trong MD I2; FLOW-002/003 liên quan. NOT_TESTED.
- **Thiếu:** quy tắc mã tài sản; danh sách trạng thái chính thức; chính sách giá trị/khấu hao (ngoài phạm vi hiện tại).

### 2.6 Kho
- **Mô tả:** C6 INV-FR-001.
- **Đủ rõ?** Cơ bản.
- **Đầu vào:** D-002, Q-10.
- **Quy tắc:** mã kho duy nhất; có người phụ trách.
- **Dữ liệu:** warehouses.
- **Lỗi:** trùng mã, ngừng kho còn tồn.
- **Kiểm thử:** INV-001..003 (MD). NOT_TESTED.
- **Thiếu:** kho con/vị trí; quy tắc ngừng kho.

### 2.7 Nhập kho
- **Mô tả:** C6 INV-FR-002, FLOW-002.
- **Đủ rõ?** Khá.
- **Đầu vào:** D-002, D-003, Q-11/Q-12.
- **Quy tắc:** số lượng > 0; chứng từ; transaction; không ghi nhận trùng khi bấm lưu nhiều lần; audit log.
- **Dữ liệu:** inventory_documents, inventory_document_lines, stock_transactions.
- **Lỗi:** số lượng <=0, kho/thiết bị không tồn tại, double-submit, lỗi transaction.
- **Kiểm thử:** FLOW-002, INV-004/005/010. NOT_TESTED.
- **Thiếu:** quy trình duyệt/chốt phiếu (OPEN Q-12); đơn vị tính/số lẻ.

### 2.8 Xuất kho
- **Mô tả:** C6 INV-FR-003, FLOW-005.
- **Đủ rõ?** Khá.
- **Đầu vào:** D-002/D-003, quy tắc người nhận.
- **Quy tắc:** không xuất vượt tồn; không số lượng <=0; transaction; liên kết người/đơn vị nhận.
- **Dữ liệu:** inventory_documents/_lines, stock_transactions.
- **Lỗi:** vượt tồn, kho trống, double-submit, thiếu người nhận.
- **Kiểm thử:** FLOW-003/005. NOT_TESTED.
- **Thiếu:** định nghĩa "tồn khả dụng" theo serial/số lượng.

### 2.9 Điều chỉnh tồn kho
- **Mô tả:** C6 INV-FR-006, C8 STK.
- **Đủ rõ?** Thấp-trung bình (có nguyên tắc nhưng quy trình duyệt OPEN).
- **Đầu vào:** Q-12, vai trò duyệt.
- **Quy tắc:** chỉ vai trò có quyền; bắt buộc lý do; không sửa trực tiếp số dư; điều chỉnh qua giao dịch/chứng từ.
- **Dữ liệu:** inventory_documents/stock_transactions hoặc adjustment records.
- **Lỗi:** thiếu lý do, người không có quyền, điều chỉnh làm âm tồn.
- **Kiểm thử:** STK/FLOW-007. NOT_TESTED.
- **Thiếu:** quy trình duyệt; loại điều chỉnh; biên bản bắt buộc?

### 2.10 Bàn giao thiết bị
- **Mô tả:** C7 ASG-FR-001, FLOW-003.
- **Đủ rõ?** Khá.
- **Đầu vào:** D-003, D-006.
- **Quy tắc:** không bàn giao vượt tồn khả dụng; có người/đơn vị nhận; ghi tình trạng/phụ kiện; transaction; mã biên bản duy nhất.
- **Dữ liệu:** assignments, assignment_lines.
- **Lỗi:** vượt tồn, thiết bị đang bảo trì/hỏng không cho giao, double-submit.
- **Kiểm thử:** FLOW-003. NOT_TESTED.
- **Thiếu:** mẫu biên bản; quy tắc với thiết bị serial.

### 2.11 Thu hồi thiết bị
- **Mô tả:** C7 ASG-FR-002/003, FLOW-004.
- **Đủ rõ?** Khá.
- **Đầu vào:** D-003.
- **Quy tắc:** không xóa lịch sử bàn giao gốc; không trả vượt số đang bàn giao; kiểm tra tình trạng khi trả; thiết bị hỏng chuyển luồng bảo trì.
- **Dữ liệu:** assignments/assignment_lines (trạng thái trả) hoặc returns/return_details (theo MD 03 - mâu thuẫn schema).
- **Lỗi:** trả vượt, trả trùng, thiếu tình trạng.
- **Kiểm thử:** FLOW-004. NOT_TESTED.
- **Thiếu:** mô hình dữ liệu thu hồi chưa thống nhất (xem báo cáo 04).

### 2.12 Bảo trì và sửa chữa
- **Mô tả:** C9 MNT-FR-001..004, FLOW-008.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** danh sách trạng thái bảo trì (OPEN), quyền.
- **Quy tắc:** không xóa lịch sử; thiết bị đang sửa chữa không được cấp phát; lưu kết quả/chi phí.
- **Dữ liệu:** maintenance_records.
- **Lỗi:** chuyển trạng thái không hợp lệ, thiết bị không tồn tại.
- **Kiểm thử:** FLOW-008. NOT_TESTED.
- **Thiếu:** workflow trạng thái chuẩn; thông báo đến hạn (nền tảng notification chưa xác nhận).

### 2.13 Báo cáo và thống kê
- **Mô tả:** C11 REP, UI-REP-CENTER.
- **Đủ rõ?** Trung bình (có danh sách 12 báo cáo, thiếu đặc tả cột/bộ lọc chi tiết từng báo cáo).
- **Đầu vào:** D-001/D-002/D-003 ảnh hưởng số liệu; quyền xem.
- **Quy tắc:** lọc theo quyền; không lộ trường nhạy cảm; xuất file phải mở được và đúng bộ lọc.
- **Dữ liệu:** truy vấn tổng hợp từ các bảng nghiệp vụ.
- **Lỗi:** số liệu sai do truy vấn, lộ dữ liệu, xuất lỗi font tiếng Việt.
- **Kiểm thử:** REP-005 (MD), kiểm tra chéo DB. NOT_TESTED.
- **Thiếu:** mẫu báo cáo chính thức; định nghĩa từng cột/bộ lọc/công thức.

### 2.14 Tài khoản người dùng
- **Mô tả:** C1 AUTH-FR-001..004.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** D-008/D-009, Q-04.
- **Quy tắc:** không mật khẩu rõ; không tự nâng quyền; không xóa admin cuối; audit log cho thay đổi quyền.
- **Dữ liệu:** users, roles, role_permissions.
- **Lỗi:** đăng nhập sai, khóa tài khoản, mất phiên.
- **Kiểm thử:** AUTH tests, FLOW-009. NOT_TESTED.
- **Thiếu:** chính sách mật khẩu, số lần sai, khôi phục tài khoản.

### 2.15 Vai trò và quyền hạn
- **Mô tả:** B2, E6, MD AUTH-001/005/007.
- **Đủ rõ?** Thấp (mới là mô hình đề xuất).
- **Đầu vào:** Q-05 (4 vai trò hay khác? quyền theo phòng ban?).
- **Quy tắc:** kiểm quyền ở tầng use case; UI chỉ ẩn/hiện.
- **Dữ liệu:** roles, permissions, role_permissions.
- **Lỗi:** bypass quyền, leo thang đặc quyền.
- **Kiểm thử:** FLOW-009. NOT_TESTED.
- **Thiếu:** ma trận quyền hành động × vai trò × phạm vi dữ liệu (chưa chốt).

### 2.16 Nhật ký hoạt động
- **Mô tả:** C13, bảng audit_logs.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** chính sách lưu before/after, retention.
- **Quy tắc:** không ghi mật khẩu/token/bí mật; ghi ai/làm gì/khi nào/đối tượng/kết quả.
- **Dữ liệu:** audit_logs.
- **Lỗi:** mất log, log chứa dữ liệu nhạy cảm, log quá lớn.
- **Kiểm thử:** test hành động tạo log; test không có secret. NOT_TESTED.
- **Thiếu:** chính sách masking/retention.

### 2.17 Sao lưu và khôi phục
- **Mô tả:** C14, SPEC 07, AC04.
- **Đủ rõ?** Trung bình.
- **Đầu vào:** D-007, D-004 (đính kèm có backup không).
- **Quy tắc:** backup an toàn SQLite; có manifest/checksum; restore có xác nhận và backup trước; không cloud khi chưa duyệt.
- **Dữ liệu:** file backup DB + đính kèm + manifest.
- **Lỗi:** backup hỏng, restore làm mất dữ liệu hiện tại, thiếu file đính kèm.
- **Kiểm thử:** FLOW-010. NOT_TESTED.
- **Thiếu:** vị trí lưu, số bản giữ, mã hóa backup.

### 2.18 Cài đặt ứng dụng
- **Mô tả:** MASTER_PLAN/00 (app settings), bảng app_settings.
- **Đủ rõ?** Thấp.
- **Đầu vào:** các quyết định D-007/D-008.
- **Quy tắc:** không lưu bí mật trong settings dạng rõ.
- **Dữ liệu:** app_settings.
- **Lỗi:** cấu hình sai làm hỏng luồng.
- **Kiểm thử:** unit/settings UI. NOT_TESTED.
- **Thiếu:** danh sách setting keys, default, phạm vi quyền.

### 2.19 Giao diện tiếng Việt
- **Mô tả:** D1-D3, SPEC 04, MASTER_PLAN/05.
- **Đủ rõ?** Trung bình (có nguyên tắc và danh sách màn hình tối thiểu).
- **Đầu vào:** chốt thương hiệu/tên app (Q-19).
- **Quy tắc:** nhãn tiếng Việt, không placeholder-only, trạng thái loading/empty/error, responsive phone/tablet.
- **Dữ liệu:** không riêng (UI).
- **Lỗi:** lỗi font/encoding, tràn layout, text hardcode sai.
- **Kiểm thử:** UI-001..004 (catalog). NOT_TESTED.
- **Thiếu:** wireframe chi tiết, bảng chuỗi ngôn ngữ, quy tắc format ngày/tiền/số.

### 2.20 Hoạt động ngoại tuyến
- **Mô tả:** B1/B4, nguyên tắc offline-first.
- **Đủ rõ?** Khá về nguyên tắc, thấp về ràng buộc kỹ thuật.
- **Đầu vào:** D-001.
- **Quy tắc:** nghiệp vụ cốt lõi chạy local; không phụ thuộc mạng.
- **Dữ liệu:** SQLite local.
- **Lỗi:** mất DB, xung đột khi mở nhiều tiến trình.
- **Kiểm thử:** QA-004 offline/restart. NOT_TESTED.
- **Thiếu:** kịch bản mất điện/kill app giữa transaction; kích thước DB lớn.

### 2.21 Tính năng AI tùy chọn (giai đoạn cuối)
- **Mô tả:** P16, AI tasks AI-001..AI-009, B1/B3 (AI local, không tự quyết định).
- **Đủ rõ?** Thấp.
- **Đầu vào:** D-010, hạ tầng model local, chính sách dữ liệu.
- **Quy tắc:** AI không tự quyết định nghiệp vụ; không gửi dữ liệu nhạy cảm ra ngoài; chỉ hỗ trợ khi được duyệt.
- **Dữ liệu:** logs/status/metadata (không dữ liệu nhân sự nhạy cảm).
- **Lỗi:** lộ dữ liệu qua prompt, AI hành động vượt quyền.
- **Kiểm thử:** AI-001..009 đều NOT_STARTED. NOT_TESTED.
- **Thiếu:** use case AI cụ thể; mô hình; đánh giá rủi ro privacy.

## 3. NHẬN ĐỊNH TỔNG HỢP

- Không nhóm nào đạt mức "đủ rõ để code ngay" nếu chưa chốt các quyết định OPEN liên quan.
- Nhóm tương đối rõ về nghiệp vụ: nhập/xuất/bàn giao/thu hồi (nhưng bị chặn bởi D-002/D-003).
- Nhóm mơ hồ nhất: quyền theo phạm vi, báo cáo chi tiết, AI, cài đặt, chính sách backup.
- Tất cả nhóm đều **NOT_IMPLEMENTED / NOT_TESTED**.

## 4. ĐỀ XUẤT

- Chốt D-001/D-002/D-003/D-008/D-009/D-010 trước.
- Lập ma trận quyền (role × action × data scope) và danh sách trạng thái enum chính thức.
- Chuẩn hóa thuật ngữ "kiểm kê" (stocktaking) vs "thu hồi" (return) trong phase/task.
