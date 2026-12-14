# 04 – ĐẶC TẢ MÀN HÌNH VÀ HÀNH VI UI

**Trạng thái:** DRAFT; cần duyệt theo mẫu thực tế trước khi đóng UI.  
**Nguồn:** MASTER_SPEC phần C và D; kế hoạch DOCX các task CORE/HR/ORG/EQ/INV/ASG/MNT/REP/BKP/UI.

## 1. Mục tiêu
Giao diện tiếng Việt, ưu tiên Android phone/tablet, responsive portrait/landscape. Không tự tạo số liệu giả. Mọi màn hình phải có loading, empty, error/retry, permission-denied phù hợp.

## 2. Đặc tả màn hình nguồn
## D3. Mẫu màn hình bắt buộc
Mỗi màn hình cần đặc tả trước khi code:
- Mã màn hình.
- Mục tiêu.
- Vai trò được truy cập.
- Thành phần giao diện.
- Trường dữ liệu và quy tắc validation.
- Hành động/nút.
- Điều hướng vào/ra.
- Loading/empty/error state.
- Hành vi trên điện thoại.
- Hành vi trên máy tính bảng.
- Kiểm thử widget.

Danh sách màn hình tối thiểu:
- UI-AUTH-LOGIN
- UI-DASH-HOME
- UI-HR-LIST
- UI-HR-FORM
- UI-HR-DETAIL
- UI-ORG-LIST
- UI-ORG-FORM
- UI-EQ-LIST
- UI-EQ-FORM
- UI-EQ-DETAIL
- UI-WH-LIST
- UI-INV-RECEIPT
- UI-INV-ISSUE
- UI-ASG-CREATE
- UI-ASG-RETURN
- UI-STK-SESSION
- UI-MNT-LIST
- UI-MNT-DETAIL
- UI-REP-CENTER
- UI-USER-MANAGEMENT
- UI-SETTINGS-BACKUP

---



## 3. Quy ước component và trạng thái
| Thành phần | Yêu cầu |
|---|---|
| App shell | navigation theo kích thước; không mất trạng thái form khi đổi layout |
| List | search, filter, sort, pagination/limit, empty, loading, error, retry |
| Form | validation tại field, disable submit khi invalid/loading, chống double submit, cảnh báo unsaved changes |
| Detail | nhóm thông tin, lịch sử, attachment chỉ khi quyền cho phép |
| Dialog | xác nhận thao tác không dễ đảo ngược; nêu rõ hậu quả |
| Permission | kiểm tra ở UI để ẩn/disable và bắt buộc kiểm tra lại ở use case/repository boundary |
| Tablet | tận dụng không gian nhưng không kéo dài form thành một cột quá rộng |
| Accessibility | text scale, contrast, focus order, touch target hợp lý |
| Vietnamese | font hỗ trợ tiếng Việt, định dạng ngày/số/tiền theo locale được duyệt |

## 4. Danh mục màn hình cần trace
- SCR-AUTH-01: Đăng nhập.
- SCR-DASH-01: Tổng quan.
- SCR-ORG-01/02: Danh sách và biểu mẫu đơn vị/chức vụ.
- SCR-HR-01/02/03: Danh sách, form, chi tiết nhân sự.
- SCR-EQ-01/02/03: Danh sách, form, chi tiết thiết bị.
- SCR-INV-01/02/03: Danh sách kho, chứng từ nhập/xuất, thẻ kho.
- SCR-ASG-01/02/03: danh sách, bàn giao, thu hồi.
- SCR-STK-01/02: đợt kiểm kê và đối chiếu.
- SCR-MNT-01/02: danh sách và hồ sơ bảo trì.
- SCR-DOC-01: tài liệu đính kèm.
- SCR-REP-01: bộ lọc và báo cáo.
- SCR-USER-01: tài khoản/vai trò.
- SCR-BKP-01: sao lưu/phục hồi.
Các ID SCR ở đây là mã quản lý bổ sung đề xuất, chưa thay thế ID chính thức nếu nguồn có mã khác.

## 5. Phiếu chi tiết cho mỗi màn hình
Mỗi screen spec phải ghi:
1. Mục tiêu và vai trò được truy cập.
2. Route name/path và deep-link policy.
3. Bố cục phone/tablet/landscape.
4. Danh sách field: label, type, required, source, formatter, validator, privacy class.
5. Hành động: create/read/update/disable/export/approve.
6. Điều kiện enable/disable và confirmation.
7. Loading/empty/error/offline/permission denied.
8. Accessibility, text scale, keyboard behavior.
9. Widget test: normal, empty, error, permission, overflow, validation.
10. Use case/repository liên quan và query bounds.
