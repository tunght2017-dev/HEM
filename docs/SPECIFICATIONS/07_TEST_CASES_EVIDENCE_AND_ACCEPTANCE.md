# 07 – KẾ HOẠCH KIỂM THỬ, BẰNG CHỨNG VÀ NGHIỆM THU

**Trạng thái:** DRAFT; test results phải là kết quả chạy thật.

# PHẦN H — KIỂM THỬ VÀ TIÊU CHÍ NGHIỆM THU

## H1. Các tầng kiểm thử
1. Unit test: validator, use case, quy tắc tính tồn, phân quyền.
2. Repository/database test: CRUD, transaction, foreign key, migration.
3. Widget test: giao diện, validation, trạng thái tải/lỗi/rỗng.
4. Integration test: luồng nghiệp vụ từ UI tới DB.
5. Regression test: kiểm tra chức năng cũ sau mỗi thay đổi.
6. Manual test: thao tác thật trên điện thoại/máy tính bảng Android.
7. Backup/restore test: sao lưu và phục hồi dữ liệu thử nghiệm.

## H2. Các luồng tích hợp bắt buộc

### FLOW-001 — Tạo nhân sự
Tạo nhân sự hợp lệ → xuất hiện trong danh sách → tìm kiếm được → mở chi tiết đúng → sửa một trường → lịch sử cập nhật ghi nhận.

### FLOW-002 — Nhập kho
Tạo kho → tạo thiết bị → lập phiếu nhập → xác nhận → tồn tăng đúng → thẻ kho có giao dịch.

### FLOW-003 — Xuất/bàn giao
Chọn thiết bị có tồn → lập phiếu xuất/bàn giao → xác nhận → tồn khả dụng giảm đúng → hồ sơ người nhận hiển thị thiết bị đang giữ.

### FLOW-004 — Thu hồi
Chọn bàn giao đang hiệu lực → ghi nhận trả → kiểm tra tình trạng → trạng thái thiết bị/tồn thay đổi đúng quy tắc → lịch sử bàn giao vẫn còn.

### FLOW-005 — Xuất vượt tồn
Lập phiếu xuất lớn hơn tồn → hệ thống từ chối → DB không thay đổi → có thông báo dễ hiểu.

### FLOW-006 — Điều chuyển kho
Tạo điều chuyển giữa hai kho → kho nguồn giảm, kho đích tăng cùng số lượng → tổng số lượng toàn hệ thống không đổi.

### FLOW-007 — Kiểm kê chênh lệch
Tạo đợt → nhập số thực tế khác sổ → hệ thống tính chênh lệch → không tự điều chỉnh → người có quyền xử lý theo quy trình.

### FLOW-008 — Bảo trì
Tạo yêu cầu → cập nhật trạng thái → hoàn tất → lịch sử thiết bị có bản ghi.

### FLOW-009 — Phân quyền
Đăng nhập từng vai trò → thử truy cập chức năng được phép và không được phép → quyền được kiểm tra cả ở tầng nghiệp vụ.

### FLOW-010 — Backup/restore
Tạo dữ liệu giả → backup → kiểm tra backup → phục hồi vào môi trường thử → đối chiếu số bản ghi và tệp đính kèm.

## H3. Điều kiện một task được PASSED
- Tất cả tiêu chí chấp nhận của task đạt.
- Lệnh kiểm thử đã chạy và có mã thoát.
- Không còn lỗi nghiêm trọng liên quan.
- Regression test liên quan đạt.
- Tệp ngoài phạm vi không bị thay đổi.
- Có báo cáo task và bằng chứng.
`PASSED` không đồng nghĩa `APPROVED`. Người dùng mới nghiệm thu cuối cùng.

---



## 1. Test case convention
- ID: `UT-<MODULE>-nnn`, `DBT-nnn`, `WGT-<SCREEN>-nnn`, `IT-FLOW-nnn`, `SEC-nnn`, `BKP-nnn`, `MAN-nnn`.
- Mỗi test: preconditions, fixture, steps, expected, actual, result, command, exit code, evidence path, timestamp, build/device.
- Không đánh dấu PASS nếu thiếu actual result hoặc log.
- Không dùng dữ liệu nhân sự thật trong fixture; dùng dữ liệu giả.
- Test lỗi phải xác minh database không thay đổi khi transaction rollback.

## 2. Điều kiện nghiệm thu module
- Requirement IDs được trace đến code/test.
- Unit/repository/widget/integration tests phù hợp đã chạy.
- Regression liên quan đạt.
- Flutter analyze không có lỗi; warning phải được đánh giá.
- Chạy thử UI trên Android phone/tablet mục tiêu nếu module có UI.
- Không có file ngoài allowlist bị sửa.
- Có báo cáo task và bằng chứng.
- `PASSED` do OpenCode đề xuất; `APPROVED` chỉ chủ dự án.

## 3. Cổng release
Không build release/ký/phát hành cho tới khi:
- toàn bộ requirement đã được duyệt và trace;
- QA tổng thể không còn blocker nghiêm trọng;
- quyền và privacy được kiểm thử;
- backup/restore được thử thành công;
- APK debug được cài và smoke test;
- chính sách ký/package ID/version được duyệt;
- chủ dự án phê duyệt release.
