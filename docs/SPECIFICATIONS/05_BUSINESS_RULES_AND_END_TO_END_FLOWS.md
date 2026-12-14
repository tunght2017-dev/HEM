# 05 – ĐẶC TẢ NGHIỆP VỤ VÀ LUỒNG ĐẦU CUỐI

**Trạng thái:** DRAFT; các trạng thái, phê duyệt và mẫu chứng từ phụ thuộc quyết định OPEN.

## 1. Đặc tả chức năng nguồn
# PHẦN C — ĐẶC TẢ CHỨC NĂNG CHI TIẾT

## C1. Đăng nhập và phiên làm việc (`AUTH`)

### AUTH-FR-001 — Đăng nhập
- Mục tiêu: xác thực người dùng trước khi truy cập dữ liệu được bảo vệ.
- Đầu vào: tên đăng nhập/email/tài khoản theo phương án được duyệt; mật khẩu.
- Xử lý: kiểm tra trường bắt buộc, kiểm tra tài khoản tồn tại, trạng thái tài khoản, xác minh mật khẩu an toàn.
- Đầu ra: vào màn hình chính nếu hợp lệ; thông báo chung nếu không hợp lệ, tránh tiết lộ tài khoản có tồn tại hay không.
- Ngoại lệ: tài khoản bị khóa/ngừng hoạt động; dữ liệu xác thực lỗi; cơ sở dữ liệu không truy cập được.
- Kiểm thử: bỏ trống trường; mật khẩu sai; tài khoản không hoạt động; đăng nhập hợp lệ; đóng/mở lại ứng dụng.
- Tiêu chí đạt: không vào được màn hình bảo vệ khi chưa xác thực; không lưu mật khẩu dạng rõ.

### AUTH-FR-002 — Đăng xuất
- Xóa trạng thái phiên trong bộ nhớ an toàn; quay về màn hình đăng nhập.
- Kiểm thử: bấm đăng xuất; dùng nút Back; mở lại màn hình trước bằng điều hướng.
- Tiêu chí đạt: không truy cập lại dữ liệu bảo vệ bằng phiên đã đăng xuất.

### AUTH-FR-003 — Đổi mật khẩu
- Yêu cầu mật khẩu hiện tại và mật khẩu mới theo chính sách được duyệt.
- Không ghi mật khẩu vào log.
- Kiểm thử: mật khẩu hiện tại sai; mật khẩu mới không đạt chính sách; đổi thành công; đăng nhập lại.

### AUTH-FR-004 — Quản lý người dùng và vai trò
- Tạo/sửa/ngừng kích hoạt tài khoản; gán vai trò; xem trạng thái.
- Không cho người dùng tự nâng quyền.
- Không cho xóa tài khoản quản trị cuối cùng.
- Mọi thay đổi quyền phải ghi audit log.

## C2. Trang tổng quan (`DASH`)

### DASH-FR-001 — Thẻ thống kê
Hiển thị số liệu tổng hợp có quyền xem, ví dụ:
- Tổng nhân sự đang làm việc.
- Số nhân sự theo đơn vị.
- Tổng thiết bị/tài sản đang quản lý.
- Số thiết bị trong kho.
- Số thiết bị đang bàn giao/sử dụng.
- Số thiết bị hỏng/đang sửa chữa.
- Công việc bảo trì đến hạn.

Chỉ hiển thị chỉ số khi dữ liệu và quyền truy cập cho phép. Không hiển thị số giả để lấp chỗ trống.

### DASH-FR-002 — Điều hướng nhanh
Mỗi thẻ mở đúng danh sách đã lọc tương ứng. Có trạng thái tải, rỗng và lỗi.

## C3. Quản lý nhân sự (`HR`)

### HR-FR-001 — Danh sách nhân sự
- Cột cơ bản đề xuất: mã nhân viên, họ tên, đơn vị, chức vụ, trạng thái.
- Tìm kiếm theo mã/tên; lọc theo đơn vị/chức vụ/trạng thái; sắp xếp.
- Phân trang hoặc tải theo lô nếu dữ liệu lớn.
- Không tải toàn bộ dữ liệu không cần thiết.
- Kiểm thử: từ khóa có dấu/không dấu nếu hỗ trợ; không có kết quả; lọc kết hợp; quyền hạn chế.

### HR-FR-002 — Tạo hồ sơ nhân sự
Các trường đề xuất:
- `employee_code` — mã nhân viên, bắt buộc, duy nhất.
- `full_name` — họ tên, bắt buộc.
- `date_of_birth` — ngày sinh, tùy chọn theo chính sách.
- `gender` — tùy chọn; không ép buộc nếu không cần nghiệp vụ.
- `phone` — số liên hệ, tùy chọn.
- `email` — email, tùy chọn.
- `address` — địa chỉ, tùy chọn và hạn chế quyền xem.
- `department_id` — đơn vị/phòng ban.
- `position_id` — chức vụ.
- `hire_date` — ngày bắt đầu làm việc.
- `employment_status` — trạng thái.
- `notes` — ghi chú.
- `photo_path`/tài liệu — chỉ khi được duyệt.
- Các trường nhạy cảm khác: không tự thêm; cần xác nhận mục đích và quyền truy cập.

Kiểm tra:
- Mã nhân viên không trùng.
- Họ tên không rỗng.
- Ngày hợp lệ.
- Đơn vị/chức vụ phải tồn tại và đang hoạt động nếu được chọn.
- Không tự suy diễn trường bắt buộc ngoài danh sách đã chốt.

### HR-FR-003 — Xem chi tiết hồ sơ
Hiển thị các nhóm: thông tin chung, công tác, thiết bị đang bàn giao, lịch sử thay đổi, tài liệu (nếu có quyền).
Không hiển thị trường bị cấm theo vai trò.

### HR-FR-004 — Cập nhật hồ sơ
- Kiểm tra quyền trước khi lưu.
- Ghi lịch sử các trường quan trọng đã thay đổi.
- Có xác nhận trước khi lưu thay đổi lớn nếu phù hợp.
- Không ghi đè mất dữ liệu do hai màn hình chỉnh sửa đồng thời; cần kiểm tra phiên bản cập nhật hoặc thông báo xung đột.

### HR-FR-005 — Thay đổi trạng thái nhân sự
Các trạng thái mẫu `ACTIVE`, `ON_LEAVE`, `SUSPENDED`, `LEFT` chỉ là đề xuất. Danh sách chính thức cần người dùng duyệt.
- Không xóa hồ sơ khi nhân sự nghỉ việc.
- Kiểm tra thiết bị đang bàn giao trước khi chuyển trạng thái nghỉ việc.
- Cảnh báo và yêu cầu xử lý thiết bị còn giữ.
- Ghi người thực hiện, thời điểm và lý do.

### HR-FR-006 — Lịch sử công tác
Theo dõi các lần chuyển đơn vị/chức vụ và thời gian hiệu lực. Không ghi đè lịch sử cũ.

## C4. Đơn vị, phòng ban, chức vụ (`ORG`)

### ORG-FR-001 — Quản lý đơn vị
- Mã đơn vị, tên đơn vị, đơn vị cha (nếu có), mô tả, trạng thái.
- Hỗ trợ cây tổ chức nếu nghiệp vụ cần.
- Chặn vòng lặp khi chọn đơn vị cha.
- Không xóa đơn vị đang được nhân sự/giao dịch tham chiếu; chỉ ngừng hoạt động hoặc chuyển dữ liệu theo quy trình được duyệt.

### ORG-FR-002 — Quản lý chức vụ
- Mã chức vụ, tên chức vụ, mô tả, trạng thái.
- Không xóa cứng chức vụ đã được dùng trong lịch sử.

### ORG-FR-003 — Điều chuyển nhân sự
- Chọn nhân sự, đơn vị/chức vụ mới, ngày hiệu lực, lý do.
- Xác nhận trước khi ghi.
- Lưu lịch sử trước/sau.
- Kiểm thử điều chuyển có hiệu lực tương lai, ngày không hợp lệ, quyền không đủ.

## C5. Quản lý thiết bị/tài sản (`EQ`)

### EQ-FR-001 — Danh mục thiết bị
Trường đề xuất:
- `asset_id` — ID nội bộ.
- `asset_code` — mã tài sản/thiết bị, duy nhất theo quy tắc được duyệt.
- `name` — tên thiết bị.
- `category_id` — nhóm thiết bị.
- `unit` — đơn vị tính.
- `brand_model` — hãng/model, tùy chọn.
- `serial_number` — số serial, tùy chọn; có thể cần duy nhất nếu có.
- `purchase_date` — ngày mua/tiếp nhận.
- `purchase_cost` — giá trị, tùy chọn và có quyền xem riêng.
- `source` — nguồn hình thành/tiếp nhận.
- `warehouse_id` — kho hiện tại nếu ở kho.
- `location_text` — vị trí lưu trữ.
- `condition_status` — tình trạng.
- `asset_status` — trạng thái nghiệp vụ.
- `notes` — ghi chú.
- `photo_path` — ảnh nếu được bật.

Không bắt buộc tất cả thiết bị phải có serial hoặc giá trị mua. Quy tắc mã hóa tài sản cần xác nhận.

### EQ-FR-002 — Danh sách/tra cứu thiết bị
Tìm theo mã, tên, serial; lọc nhóm, tình trạng, kho, trạng thái. Có quyền thì mới xem giá trị tài sản.

### EQ-FR-003 — Chi tiết thiết bị
Hiển thị thông tin, lịch sử nhập, xuất, bàn giao, thu hồi, điều chuyển, kiểm kê, sửa chữa và bảo trì.

### EQ-FR-004 — Nhóm thiết bị
Quản lý mã nhóm, tên nhóm, mô tả, trạng thái. Chặn xóa nhóm đang được tham chiếu.

### EQ-FR-005 — Tình trạng và trạng thái
Phân biệt:
- Tình trạng vật lý: tốt, cần kiểm tra, hỏng, đang sửa... (danh sách cần duyệt).
- Trạng thái nghiệp vụ: trong kho, đang bàn giao, đang điều chuyển, ngừng sử dụng... (danh sách cần duyệt).
Không gộp hai khái niệm thành một trường nếu làm mất ý nghĩa.

## C6. Kho và giao dịch (`INV`)

### INV-FR-001 — Danh mục kho
Mã kho, tên kho, địa điểm, người phụ trách, trạng thái. Các trường người phụ trách có thể liên kết tài khoản hoặc nhân sự.

### INV-FR-002 — Nhập kho
- Tạo chứng từ nhập với mã chứng từ, ngày, kho, nguồn, người lập, ghi chú và danh sách dòng hàng.
- Mỗi dòng: thiết bị, số lượng, đơn vị, đơn giá (nếu dùng), ghi chú.
- Số lượng phải lớn hơn 0.
- Chỉ ghi nhận tồn sau khi chứng từ được xác nhận theo quy trình đã duyệt.
- Chống ghi nhận trùng khi người dùng bấm lưu nhiều lần.
- Ghi audit log.

### INV-FR-003 — Xuất kho
- Chọn kho, thiết bị, số lượng, người/đơn vị nhận, lý do, ngày xuất.
- Không cho xuất vượt tồn khả dụng.
- Không cho xuất số lượng âm hoặc bằng 0.
- Nếu xuất cho cá nhân, phải có liên kết tới hồ sơ nhân sự.
- Nếu xuất cho đơn vị, phải có liên kết tới đơn vị.
- Kiểm tra tồn và ghi giao dịch trong một transaction cơ sở dữ liệu.

### INV-FR-004 — Điều chuyển kho
- Kho nguồn, kho đích, mặt hàng, số lượng, thời điểm, người thực hiện.
- Không cho kho nguồn xuất vượt tồn.
- Không tạo giao dịch một chiều bị mất hàng; ghi cặp giảm kho nguồn/tăng kho đích trong cùng transaction.
- Nếu thất bại giữa chừng, rollback toàn bộ.

### INV-FR-005 — Thẻ kho/sổ giao dịch
Hiển thị số dư đầu kỳ, nhập, xuất, điều chuyển, điều chỉnh được duyệt và số dư sau từng giao dịch.
Không cho người dùng sửa trực tiếp số dư.

### INV-FR-006 — Điều chỉnh tồn
Chỉ vai trò được cấp quyền; bắt buộc lý do, biên bản/chứng từ nếu có, người xác nhận và audit log. Chưa có quy trình duyệt thì đặt `OPEN`, không tự tạo.

## C7. Bàn giao và thu hồi (`ASG`)

### ASG-FR-001 — Bàn giao
- Chọn thiết bị, số lượng, người nhận hoặc đơn vị nhận.
- Ghi ngày giờ, người giao, người nhận, tình trạng lúc giao, phụ kiện, ghi chú.
- Sinh mã biên bản duy nhất.
- Có thể đính kèm ảnh/tài liệu nếu được duyệt.
- Chỉ cập nhật trạng thái/tồn sau khi lưu thành công trong transaction.
- Có bản xem trước và chức năng xuất/in biên bản nếu được xác nhận.

### ASG-FR-002 — Thu hồi
- Chọn giao dịch bàn giao còn hiệu lực.
- Ghi ngày nhận lại, người nhận lại, tình trạng, phụ kiện thiếu/hỏng, ghi chú.
- Không xóa lịch sử bàn giao gốc.
- Nếu thiết bị hỏng, chuyển sang luồng kiểm tra/sửa chữa theo quyền.
- Tồn kho chỉ tăng lại khi thiết bị thực sự được xác nhận nhập kho; không mặc định mọi thiết bị thu hồi đều sẵn sàng sử dụng.

### ASG-FR-003 — Lịch sử bàn giao
Tra cứu theo người, thiết bị, đơn vị, ngày, trạng thái. Hiển thị lịch sử liên tục.

## C8. Kiểm kê (`STK`)

### STK-FR-001 — Tạo đợt kiểm kê
- Mã đợt, thời gian, kho/phạm vi, người phụ trách, trạng thái.
- Chốt phạm vi và số liệu hệ thống tại thời điểm bắt đầu.
- Không tự sửa số liệu gốc.

### STK-FR-002 — Ghi nhận thực tế
- Nhập số lượng thực tế hoặc trạng thái thực tế theo từng thiết bị.
- Ghi người kiểm, thời gian, ghi chú và bằng chứng nếu có.
- Cho phép lưu nháp.

### STK-FR-003 — Đối chiếu
Tính chênh lệch giữa sổ và thực tế. Không tự động điều chỉnh tồn. Chênh lệch cần người có quyền xem xét và phê duyệt.

### STK-FR-004 — Kết thúc kiểm kê
Khóa kết quả đã xác nhận; mọi điều chỉnh phát sinh phải tạo giao dịch điều chỉnh riêng, có lý do và nhật ký.

## C9. Bảo trì/sửa chữa (`MNT`)

### MNT-FR-001 — Tạo yêu cầu bảo trì/sửa chữa
Thiết bị, loại yêu cầu, mô tả vấn đề, người báo, ngày, mức độ ưu tiên, ảnh/tệp nếu bật.

### MNT-FR-002 — Theo dõi xử lý
Trạng thái mẫu: mới, tiếp nhận, đang xử lý, chờ linh kiện, hoàn tất, hủy — cần duyệt danh sách.
Lưu người phụ trách, thời gian, nội dung xử lý, chi phí nếu dùng và kết quả.

### MNT-FR-003 — Lịch bảo trì định kỳ
Chu kỳ, lần bảo trì gần nhất, lần đến hạn tiếp theo, người phụ trách. Không tự tạo thông báo nền nếu chưa xác nhận nền tảng và quyền thông báo.

### MNT-FR-004 — Lịch sử
Không xóa lần sửa chữa/bảo trì đã hoàn tất. Cho phép lọc theo thiết bị, thời gian, trạng thái.

## C10. Tài liệu/đính kèm (`DOC`)

- Chỉ cho phép loại tệp được hỗ trợ và giới hạn dung lượng cấu hình.
- Lưu tệp trong vùng ứng dụng; cơ sở dữ liệu lưu metadata và đường dẫn/định danh, không nhét tệp lớn trực tiếp vào trường văn bản.
- Kiểm tra tên, phần mở rộng, dung lượng và lỗi đọc/ghi.
- Khi xóa liên kết, không xóa tệp gốc nếu còn được bản ghi khác sử dụng.
- Sao lưu phải bao gồm cả tệp đính kèm hoặc báo rõ phạm vi không bao gồm.
- Không tự tải tệp lên cloud.

## C11. Báo cáo (`REP`)

Báo cáo dự kiến:
1. Danh sách nhân sự.
2. Nhân sự theo đơn vị.
3. Nhân sự theo chức vụ/trạng thái.
4. Danh mục thiết bị.
5. Thiết bị theo nhóm/tình trạng/kho.
6. Nhập-xuất-tồn theo kỳ.
7. Thiết bị đang bàn giao theo người/đơn vị.
8. Thiết bị cần thu hồi.
9. Kết quả kiểm kê/chênh lệch.
10. Thiết bị đang sửa chữa.
11. Lịch bảo trì đến hạn.
12. Nhật ký hoạt động theo quyền.

Mỗi báo cáo phải định nghĩa:
- Bộ lọc.
- Cột hiển thị.
- Quyền xem.
- Quy tắc tổng hợp.
- Cách xử lý dữ liệu trống.
- Thời điểm chốt số liệu.
- Định dạng xuất.

Xuất Excel/PDF chỉ được xem là đạt khi mở được tệp, nội dung đúng bộ lọc, không mất dấu tiếng Việt, không lộ trường người dùng không có quyền xem.

## C12. Tìm kiếm và lọc (`SEARCH`)

- Tìm kiếm phải giới hạn theo quyền.
- Kết hợp nhiều bộ lọc.
- Có nút xóa bộ lọc.
- Có trạng thái không có kết quả.
- Không tạo truy vấn SQL bằng cách nối chuỗi không an toàn; dùng tham số hóa.
- Ghi nhận và kiểm thử tìm kiếm tiếng Việt có dấu; tìm không dấu là tính năng tùy chọn cần xác nhận.

## C13. Nhật ký (`AUDIT`)

Ghi tối thiểu:
- Người thực hiện.
- Hành động.
- Loại bản ghi và ID.
- Thời điểm.
- Kết quả thành công/thất bại.
- Giá trị trước/sau đối với trường quan trọng nếu chính sách cho phép.
Không ghi mật khẩu, token, khóa bí mật hoặc dữ liệu nhạy cảm không cần thiết.

## C14. Sao lưu và phục hồi (`BKP`)

- Có chức năng tạo bản sao lưu theo cách an toàn với SQLite.
- Bao gồm cơ sở dữ liệu và tệp đính kèm theo phạm vi được công bố.
- Tên bản sao lưu có ngày giờ và phiên bản schema.
- Kiểm tra tệp sao lưu tồn tại, kích thước hợp lý và có thể đọc/khôi phục trong môi trường thử nghiệm.
- Phục hồi phải có xác nhận, cảnh báo ghi đè và tạo bản sao lưu dữ liệu hiện tại trước.
- Không tự đồng bộ backup lên cloud.
- Kiểm thử phục hồi trên bản thử nghiệm trước khi tuyên bố đạt.

---


## 2. Quy tắc nghiệp vụ cốt lõi nguồn
# PHẦN G — QUY TẮC NGHIỆP VỤ CỐT LÕI

## G1. Kho và tồn
- Không cho tồn âm.
- Mỗi giao dịch phải liên kết chứng từ.
- Không sửa số dư trực tiếp.
- Nhập/xuất/điều chuyển phải atomic trong transaction.
- Chống lưu trùng khi nhấn nút nhiều lần.
- Giao dịch đã ghi sổ chỉ sửa bằng quy trình đảo/điều chỉnh được duyệt.
- Phải xác định đơn vị tính và cách xử lý số lẻ theo từng loại hàng.

## G2. Bàn giao
- Không bàn giao vượt số lượng khả dụng.
- Một thiết bị/tài sản cá thể có thể cần quản lý theo serial/asset tag; hàng hóa số lượng lớn có thể quản lý theo số lượng. Cần người dùng xác nhận loại quản lý.
- Không coi thiết bị thu hồi là tốt/sẵn sàng nếu chưa kiểm tra.
- Mọi lần giao/nhận phải có người, thời gian và tình trạng.

## G3. Nhân sự
- Không xóa hồ sơ nhân sự đã phát sinh lịch sử/giao dịch.
- Thay đổi đơn vị/chức vụ phải lưu lịch sử.
- Trước khi nghỉ việc, cảnh báo thiết bị đang bàn giao.
- Phạm vi xem dữ liệu cá nhân phải theo quyền.

## G4. Kiểm kê
- Chụp số liệu hệ thống tại thời điểm bắt đầu kiểm kê.
- Lưu số thực tế độc lập.
- Chênh lệch không tự động điều chỉnh tồn.
- Điều chỉnh cần người có quyền và lý do.

## G5. Ngày giờ và mã chứng từ
- Định dạng ngày hiển thị: theo thiết lập địa phương.
- Lưu ngày giờ có quy ước thống nhất.
- Mã chứng từ phải duy nhất.
- Quy tắc sinh mã, tiền tố và reset theo năm/tháng là `OPEN`, không tự đặt thành chính sách.

---



## 3. Luồng đầu-cuối bắt buộc
| Flow ID | Chuỗi thao tác | Điều kiện kiểm chứng |
|---|---|---|
| FLOW-001 | Tạo nhân sự → list → search → detail → update → history | dữ liệu và lịch sử nhất quán |
| FLOW-002 | Tạo kho → thiết bị → phiếu nhập → xác nhận → tồn tăng → ledger | transaction atomic, số dư đúng |
| FLOW-003 | tồn khả dụng → xuất/bàn giao → tồn giảm → nhân sự thấy tài sản đang giữ | không cấp vượt tồn |
| FLOW-004 | bàn giao đang hiệu lực → thu hồi → kiểm tra tình trạng → cập nhật trạng thái → giữ lịch sử | không xóa lịch sử |
| FLOW-005 | xuất lớn hơn tồn | bị từ chối, DB không đổi |
| FLOW-006 | điều chuyển kho | nguồn giảm/đích tăng cùng transaction, tổng lượng không đổi |
| FLOW-007 | kiểm kê lệch | ghi actual/difference, không tự điều chỉnh |
| FLOW-008 | bảo trì | trạng thái và lịch sử thiết bị nhất quán |
| FLOW-009 | quyền từng vai trò | từ chối ở use case, không chỉ ẩn nút |
| FLOW-010 | backup/restore | đối chiếu record và attachment sau phục hồi |

## 4. Quy tắc giao dịch bắt buộc
- Chứng từ nháp không làm thay đổi ledger.
- Chỉ khi post/confirm hợp lệ mới sinh stock transaction.
- Kiểm tra tồn và ghi ledger trong cùng transaction.
- Dùng idempotency hoặc trạng thái chứng từ để chống post trùng.
- Điều chuyển ghi hai vế cùng transaction.
- Giao dịch đã post không sửa/xóa trực tiếp; dùng reversal/adjustment được duyệt.
- Mọi thao tác nhạy cảm ghi audit, nhưng không ghi password/hash secret/token.
- Nếu một bước giữa transaction lỗi: rollback toàn bộ.
