# HEM — PRODUCT SPECIFICATION

- Mã tài liệu: HEM-PS-001
- Phiên bản: 1.0
- Trạng thái: DRAFT — chờ nghiệm thu
- Dự án: HEM — Human & Equipment Management

## 1. Mục tiêu sản phẩm

HEM là ứng dụng Android quản lý nhân sự và thiết bị, tập trung dữ liệu trên một thiết bị hoặc môi trường sử dụng được người dùng cho phép.

Ứng dụng ưu tiên hoạt động ngoại tuyến, dữ liệu cục bộ, khả năng kiểm soát quyền và truy vết nghiệp vụ.

## 2. Đối tượng sử dụng

### 2.1 Administrator
- Quản lý tài khoản.
- Quản lý vai trò và quyền.
- Quản lý toàn bộ dữ liệu.
- Xem nhật ký.
- Sao lưu và phục hồi.

### 2.2 Manager
- Xem dashboard.
- Quản lý nhân sự và phòng ban theo quyền.
- Xem thiết bị và báo cáo.
- Theo dõi cấp phát, thu hồi và bảo trì.

### 2.3 Warehouse
- Xem danh mục thiết bị.
- Nhập kho.
- Xuất kho.
- Điều chỉnh kho.
- Cấp phát và tiếp nhận thu hồi theo quyền.
- Xem lịch sử giao dịch kho.

### 2.4 Viewer
- Chỉ xem các dữ liệu được cấp quyền.
- Không được tạo, sửa hoặc xóa dữ liệu.

## 3. Danh mục module

- AUTH: Tài khoản và phân quyền.
- DASH: Dashboard.
- ORG: Phòng ban và chức vụ.
- HR: Nhân sự.
- EQ: Thiết bị.
- INV: Kho.
- ASG: Cấp phát.
- RET: Thu hồi.
- MNT: Bảo trì.
- REP: Báo cáo.
- BKP: Sao lưu và phục hồi.
- AUD: Nhật ký.
- SET: Cài đặt.
- AI: Trợ lý AI cục bộ tùy chọn.

## 4. Đặc tả AUTH — Tài khoản

### Đầu vào
- Tên đăng nhập.
- Mật khẩu.
- Vai trò.
- Trạng thái tài khoản.

### Đầu ra
- Kết quả xác thực.
- Thông tin phiên đăng nhập.
- Quyền được phép sử dụng.

### Quy tắc
- Tên đăng nhập không được trùng.
- Mật khẩu không được lưu dạng văn bản.
- Tài khoản bị khóa không được đăng nhập.
- Không ghi mật khẩu vào log.
- Phân quyền phải được kiểm tra tại lớp nghiệp vụ.
- Phải có cơ chế đăng xuất và khóa phiên.

## 5. Đặc tả DASH — Dashboard

### Đầu vào
Dữ liệu tổng hợp từ các module.

### Đầu ra
- Tổng nhân sự.
- Tổng thiết bị.
- Thiết bị khả dụng.
- Thiết bị đang cấp phát.
- Thiết bị đang bảo trì.
- Tổng giao dịch kho.
- Các cảnh báo nghiệp vụ.

### Quy tắc
- Chỉ hiển thị dữ liệu người dùng được phép xem.
- Số liệu phải lấy từ database.
- Không tự tạo số liệu giả khi database trống.
- Phải có trạng thái tải, lỗi và chưa có dữ liệu.

## 6. Đặc tả ORG — Phòng ban và chức vụ

### Chức năng
- Tạo phòng ban.
- Sửa phòng ban.
- Tìm kiếm phòng ban.
- Kích hoạt hoặc ngừng hoạt động.
- Tạo và quản lý chức vụ.

### Quy tắc
- Mã phòng ban không trùng.
- Không xóa phòng ban còn nhân viên liên quan.
- Dữ liệu lịch sử phải được giữ nguyên.
- Phòng ban ngừng hoạt động không được chọn cho hồ sơ mới.

## 7. Đặc tả HR — Nhân sự

### Dữ liệu
- Mã nhân viên.
- Họ tên.
- Số điện thoại.
- Email.
- Phòng ban.
- Chức vụ.
- Ngày bắt đầu làm việc.
- Trạng thái.
- Ghi chú.

### Chức năng
- Tạo hồ sơ.
- Sửa hồ sơ.
- Xem chi tiết.
- Tìm kiếm.
- Lọc.
- Xem lịch sử công tác.
- Thay đổi trạng thái.
- Lưu trữ hồ sơ.

### Quy tắc
- Mã nhân viên duy nhất.
- Họ tên bắt buộc.
- Email và số điện thoại phải được kiểm tra định dạng nếu có.
- Không xóa cứng nhân viên đã có giao dịch.
- Thay đổi phòng ban hoặc chức vụ phải có lịch sử khi nghiệp vụ yêu cầu.

## 8. Đặc tả EQ — Thiết bị

### Dữ liệu
- Mã thiết bị.
- Tên thiết bị.
- Danh mục.
- Hãng.
- Model.
- Serial.
- Đơn vị tính.
- Ngày mua.
- Nguyên giá.
- Tình trạng.
- Trạng thái.
- Ghi chú.

### Chức năng
- Tạo thiết bị.
- Sửa thiết bị.
- Tìm kiếm.
- Lọc theo danh mục.
- Xem lịch sử.
- Thay đổi trạng thái.

### Quy tắc
- Mã thiết bị duy nhất.
- Nguyên giá không âm.
- Thiết bị có giao dịch không được xóa cứng.
- Trạng thái thiết bị phải phù hợp với trạng thái kho, cấp phát và bảo trì.

## 9. Đặc tả INV — Kho

### Chức năng
- Xem số dư kho.
- Nhập kho.
- Xuất kho.
- Điều chỉnh kho.
- Xem lịch sử giao dịch.
- Lọc theo kho, thiết bị và thời gian.

### Đầu vào giao dịch
- Thiết bị.
- Kho.
- Loại giao dịch.
- Số lượng.
- Lý do.
- Người thực hiện.

### Quy tắc
- Số lượng giao dịch phải lớn hơn 0.
- Không cho phép xuất vượt tồn khả dụng.
- Mọi điều chỉnh phải có lý do.
- Mọi giao dịch phải được ghi lịch sử.
- Cập nhật số dư và ghi lịch sử phải cùng một transaction.
- Nếu một bước thất bại, toàn bộ transaction phải rollback.

## 10. Đặc tả ASG — Cấp phát

### Đầu vào
- Nhân viên nhận.
- Thiết bị.
- Kho xuất.
- Số lượng.
- Ngày cấp.
- Người bàn giao.
- Người nhận.
- Ghi chú.

### Đầu ra
- Phiếu cấp phát.
- Chi tiết thiết bị.
- Số lượng đã cấp.
- Trạng thái phiếu.

### Quy tắc
- Nhân viên phải hợp lệ và được phép nhận.
- Thiết bị phải có tồn khả dụng.
- Không cấp phát thiết bị đang bảo trì hoặc ngừng sử dụng.
- Trừ tồn kho và ghi phiếu cấp phát trong cùng transaction.
- Không tạo phiếu trùng do thao tác lặp ngoài ý muốn.

## 11. Đặc tả RET — Thu hồi

### Đầu vào
- Phiếu cấp phát.
- Chi tiết cấp phát.
- Số lượng thu hồi.
- Ngày thu hồi.
- Tình trạng khi nhận lại.
- Người tiếp nhận.
- Ghi chú.

### Quy tắc
- Số lượng thu hồi phải lớn hơn 0.
- Không được thu hồi vượt số lượng còn giữ.
- Phải lưu tình trạng thiết bị.
- Thiết bị tốt có thể trở lại tồn khả dụng theo quy tắc kho.
- Thiết bị hỏng phải được phân loại chờ xử lý hoặc bảo trì.
- Cập nhật số đã thu hồi, số dư kho và lịch sử phải nhất quán trong transaction.

## 12. Đặc tả MNT — Bảo trì

### Dữ liệu
- Thiết bị.
- Loại bảo trì.
- Mô tả.
- Ngày bắt đầu.
- Ngày kết thúc.
- Chi phí.
- Kỹ thuật viên.
- Kết quả.
- Trạng thái.

### Quy tắc
- Không tạo phiếu cho thiết bị không tồn tại.
- Chi phí không âm.
- Lưu lịch sử sửa chữa.
- Thiết bị đang bảo trì không được cấp phát.
- Chỉ đưa thiết bị trở lại trạng thái khả dụng sau khi có xác nhận tình trạng.

## 13. Đặc tả REP — Báo cáo

Các báo cáo:
- Nhân sự theo phòng ban.
- Nhân sự theo trạng thái.
- Thiết bị theo danh mục.
- Thiết bị theo tình trạng.
- Tồn kho theo kho.
- Giao dịch nhập xuất.
- Thiết bị đang cấp phát.
- Thiết bị đã thu hồi.
- Thiết bị đang bảo trì.

Quy tắc:
- Có bộ lọc thời gian.
- Có bộ lọc danh mục hoặc phòng ban khi phù hợp.
- Tổng số phải khớp dữ liệu nguồn.
- Không tự ý làm tròn hoặc thay đổi dữ liệu gốc.
- Xuất file phải thông báo khi thành công hoặc thất bại.

## 14. Đặc tả BKP — Sao lưu và phục hồi

### Sao lưu
- Tạo bản sao dữ liệu.
- Tạo manifest.
- Tạo checksum.
- Lưu thời điểm sao lưu.
- Kiểm tra bản sao lưu.

### Phục hồi
- Kiểm tra định dạng.
- Kiểm tra checksum.
- Kiểm tra phiên bản schema.
- Tạo backup dữ liệu hiện tại.
- Phục hồi theo quy trình an toàn.
- Kiểm tra integrity sau phục hồi.

Không ghi đè database hiện hành bằng một bản backup chưa được xác minh.

## 15. Đặc tả AUD — Nhật ký

Ghi nhận tối thiểu:
- Người thực hiện.
- Hành động.
- Loại dữ liệu.
- ID dữ liệu.
- Thời điểm.
- Kết quả.
- Chi tiết cần thiết.

Không ghi mật khẩu, token hoặc dữ liệu bí mật vào nhật ký.

## 16. Đặc tả SET — Cài đặt

- Ngôn ngữ.
- Chủ đề sáng/tối.
- Định dạng ngày.
- Định dạng tiền tệ.
- Tùy chọn sao lưu.
- Thông tin phiên bản.
- Cấu hình bảo mật.

## 17. Đặc tả AI — Tùy chọn

AI chỉ được triển khai sau khi ứng dụng lõi hoàn thành và ổn định.

Điều kiện:
- Ưu tiên mô hình chạy cục bộ.
- Không gửi dữ liệu nhân sự lên dịch vụ AI cloud.
- AI không được tự sửa database.
- Mọi thao tác do AI đề xuất phải được người dùng xác nhận.
- Có thể tắt hoàn toàn AI mà không ảnh hưởng các module khác.

## 18. Yêu cầu phi chức năng

- Offline-first.
- Giao diện tiếng Việt.
- Hỗ trợ màn hình ngang và dọc.
- Tìm kiếm có phản hồi phù hợp.
- Dữ liệu được bảo toàn khi đóng/mở ứng dụng.
- Có xử lý lỗi.
- Có nhật ký.
- Có backup/restore.
- Có kiểm thử tự động.
- Có khả năng mở rộng module.
- Không phụ thuộc AI hoặc Internet để thực hiện nghiệp vụ cốt lõi.

## 19. Những điểm cần người dùng xác nhận trước khi chốt

- Một thiết bị hay nhiều thiết bị cùng sử dụng chung dữ liệu?
- Có cần quản lý nhiều kho không?
- Có cần quản lý tài sản theo từng chiếc có serial hay chỉ theo số lượng?
- Có cần ảnh nhân viên và ảnh thiết bị không?
- Có cần in phiếu bàn giao không?
- Có cần nhập dữ liệu ban đầu từ Excel không?

Không tự suy đoán các yêu cầu này. Nếu chưa được xác nhận, phải đánh dấu OPEN trong quyết định thiết kế.

## 20. Trạng thái

Tài liệu này là đặc tả sản phẩm dự thảo.
Chưa phải xác nhận nghiệm thu.
Mọi thay đổi phạm vi phải được ghi vào Decision Log.
