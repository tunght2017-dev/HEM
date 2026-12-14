# 01 – SỔ QUYẾT ĐỊNH HEM VÀ ÁNH XẠ CÂU HỎI NGUỒN

**Trạng thái toàn bộ mục chưa xác nhận: OPEN.** Việc tài liệu nguồn nêu lựa chọn hoặc ví dụ không làm lựa chọn đó trở thành quyết định đã duyệt.

## 1. Các quyết định hiện có trong HEM – giữ nguyên trạng thái
| ID | Chủ đề | Trạng thái hiện tại | Phụ thuộc chính |
|---|---|---|---|
| D-001 | Một hay nhiều thiết bị dùng chung dữ liệu | OPEN | kiến trúc, đồng bộ, backup, bảo mật |
| D-002 | Một kho hay nhiều kho | OPEN | schema kho, nhập/xuất, điều chuyển, báo cáo |
| D-003 | Thiết bị theo serial từng cá thể hay theo số lượng | OPEN | model equipment, ledger, assignment, kiểm kê |
| D-004 | Lưu ảnh nhân viên/thiết bị hay không | OPEN | attachments, storage, quyền, backup |
| D-005 | Nhập dữ liệu ban đầu từ Excel hay không | OPEN | import, mapping, validation, rollback |
| D-006 | In biên bản bàn giao và mẫu nào | OPEN | DOC, ASG, PDF, printer |
| D-007 | Chính sách backup, vị trí, số bản giữ | OPEN | BKP, storage, restore, encryption |
| D-008 | Khóa ứng dụng và thời hạn phiên | OPEN | AUTH, session, secure storage |
| D-009 | Hash mật khẩu và secure storage tương thích Android | OPEN | AUTH, package, platform |
| D-010 | Flutter/Dart và build APK trực tiếp trên Termux | OPEN | toolchain, build, release |

## 2. Các câu hỏi nguồn rộng hơn – không được bỏ sót
| Q-ID | Câu hỏi từ hồ sơ nguồn | Tình trạng | Liên hệ |
|---|---|---|---|
| Q-01 | Một thiết bị độc lập hay nhiều thiết bị dùng chung dữ liệu? | OPEN | D-001 |
| Q-02 | Chỉ local hay cần LAN/cloud; ai quản trị server? | OPEN | D-001 |
| Q-03 | Chỉ Android hay cần Windows desktop? | OPEN | D-010 / phạm vi |
| Q-04 | Đăng nhập nội bộ hay không cần đăng nhập ở bản đầu? | OPEN | D-008/D-009 |
| Q-05 | Có đúng 4 vai trò ADMIN/MANAGER/DATA_ENTRY/VIEWER và quyền theo phòng ban? | OPEN | permission matrix |
| Q-06 | Trường nhân sự nào bắt buộc/không thu thập? | OPEN | HR schema, privacy |
| Q-07 | Trạng thái nhân sự và quy tắc chuyển trạng thái? | OPEN | HR workflow |
| Q-08 | Thiết bị theo chiếc, số lượng hay kết hợp? | OPEN | D-003 |
| Q-09 | Quy tắc mã tài sản; có dùng mã hiện có? | OPEN | EQ/DB |
| Q-10 | Số kho, kho con, vị trí? | OPEN | D-002 |
| Q-11 | Đơn vị tính có cho phép số lẻ? | OPEN | INV ledger |
| Q-12 | Phiếu nhập/xuất/cấp phát/điều chỉnh có cần người duyệt thứ hai? | OPEN | workflow |
| Q-13 | Có mẫu biên bản bàn giao/thu hồi/kiểm kê sẵn? | OPEN | D-006 |
| Q-14 | Mẫu Excel/PDF báo cáo? | OPEN | REP |
| Q-15 | Loại file và giới hạn dung lượng đính kèm? | OPEN | D-004/DOC |
| Q-16 | Backup thủ công/tự động, nơi lưu, số bản? | OPEN | D-007 |
| Q-17 | Nhập dữ liệu từ Excel hay nhập tay? | OPEN | D-005 |
| Q-18 | Quy mô nhân sự, thiết bị, giao dịch/năm? | OPEN | performance/index |
| Q-19 | Tên app, logo, màu, tên đơn vị? | OPEN | UI/REL |
| Q-20 | AI trong app làm gì; không tự quyết định nhân sự? | OPEN/DEFERRED | P16 |

## 3. Chỉ mục hóa câu trả lời
Khi người dùng trả lời, tạo một bản ghi:
- Decision ID / Question ID:
- Ngày giờ xác nhận:
- Lựa chọn được xác nhận (ghi nguyên văn):
- Lý do/phạm vi:
- Các phương án bị loại (nếu người dùng nêu):
- Người xác nhận: Chủ dự án
- Tài liệu bị ảnh hưởng:
- Bảng/schema/màn hình/task/test bị ảnh hưởng:
- Cần migration hoặc change request: Có/Không
- Trạng thái: CONFIRMED
Không được tự điền lựa chọn.

## 4. Quy tắc không chặn quá mức
Có thể làm các task chỉ đọc, kiểm toán, thiết kế shell không phụ thuộc lựa chọn OPEN. Phải BLOCKED trước các task cần khóa schema, quyền, luồng phê duyệt, asset tracking, backup policy hoặc build toolchain chưa kiểm chứng.
