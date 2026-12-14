# HỒ SƠ TỔNG THỂ BÀN GIAO CHO VS CODE / OPENCODE
## Dự án: ỨNG DỤNG QUẢN LÝ NHÂN SỰ VÀ THIẾT BỊ

- Mã dự án: `QUAN_LY_NHAN_SU_THIET_BI`
- Phiên bản hồ sơ: `1.0`
- Ngày lập: `12/12/2026`
- Đối tượng đọc: Chủ dự án, VS Code, OpenCode, Ollama/Qwen và người kiểm thử.
- Mục đích: Đây là **một tệp nguồn duy nhất** tập hợp yêu cầu phần mềm (SRS), đặc tả kỹ thuật, quy tắc nghiệp vụ, cấu trúc dữ liệu, tiêu chuẩn giao diện, kế hoạch triển khai, kiểm thử và quy trình điều khiển AI.
- Nguyên tắc: Đọc toàn bộ hồ sơ trước khi sửa mã. Không tự suy đoán các quyết định còn bỏ ngỏ. Không sửa dự án khác.

---

# PHẦN A — CHỈ THỊ BẮT BUỘC CHO VS CODE / OPENCODE

## A1. Vai trò của hồ sơ

Hồ sơ này là nguồn yêu cầu chính thức của dự án. Khi có mâu thuẫn giữa mã nguồn hiện tại, ghi chú tạm thời và hồ sơ này:
1. Không tự ý ghi đè dữ liệu hoặc quyết định đã được người dùng xác nhận.
2. Dừng tại điểm mâu thuẫn.
3. Ghi rõ nội dung, tệp, dòng hoặc nhiệm vụ bị ảnh hưởng.
4. Đề xuất các phương án và chờ người dùng xác nhận.
5. Sau khi được xác nhận, cập nhật hồ sơ trước khi tiếp tục viết mã.

Không coi nội dung mang nhãn `CHỜ XÁC NHẬN` là yêu cầu đã chốt.

## A2. Chỉ thị đầu tiên — chưa được lập trình ngay

Khi nhận hồ sơ:
1. Đọc từ đầu đến cuối tệp này.
2. Kiểm tra thư mục làm việc hiện tại và đường dẫn tuyệt đối.
3. Xác nhận đây đúng là workspace của dự án `QUAN_LY_NHAN_SU_THIET_BI`.
4. Kiểm tra Git, nhánh hiện tại, trạng thái thay đổi và các tệp chưa được commit.
5. Kiểm tra môi trường Windows, Flutter, Dart, Android SDK, Java, VS Code và OpenCode; chỉ kiểm tra, chưa cài hoặc nâng cấp.
6. Tạo báo cáo `ENV-001` bằng kết quả thực tế.
7. Không tạo mã ứng dụng, không tự cài package, không thay đổi cấu hình máy cho đến khi người dùng xem và đồng ý với báo cáo môi trường.

Mỗi lần chỉ hướng dẫn/chạy **một lệnh hoặc một thao tác nhỏ**. Chờ kết quả thực tế rồi mới sang lệnh tiếp theo.

## A3. Cách xử lý nội dung chưa rõ

Dùng đúng các nhãn:
- `CONFIRMED`: người dùng đã xác nhận.
- `PROPOSED`: phương án đề xuất, chưa được xác nhận.
- `OPEN`: còn thiếu thông tin.
- `BLOCKED`: không thể làm an toàn/chính xác nếu chưa có quyết định.
- `DEFERRED`: chủ động để giai đoạn sau.

Không tự chuyển `PROPOSED`, `OPEN` hoặc `DEFERRED` thành `CONFIRMED`.

## A4. Những việc bị cấm nếu chưa được người dùng duyệt

- Xóa dữ liệu, thư mục, tệp, dự án, bản sao lưu hoặc lịch sử Git.
- Chạy `git reset --hard`, `git clean`, lệnh xóa hàng loạt hoặc ghi đè thư mục.
- Xóa/sửa các dự án AI-DOCUMENT V7, V9, V10, các bản sao lưu hoặc dự án OpenClaw cũ.
- Tự di chuyển workspace hoặc đổi tên thư mục dự án.
- Tự ý thay đổi schema theo cách làm mất dữ liệu.
- Tự ý thay đổi cơ chế đăng nhập, phân quyền hoặc chính sách lưu dữ liệu.
- Gửi ảnh, hồ sơ nhân sự, dữ liệu cá nhân hoặc dữ liệu nội bộ lên dịch vụ AI/cloud.
- Tự tạo tài khoản thật, mật khẩu mặc định dùng trong phát hành, khóa ký hoặc bí mật.
- Tự phát hành APK chính thức hoặc thay đổi khóa ký.
- Tự kết luận một chức năng đạt chỉ vì mã biên dịch thành công.

---

# PHẦN B — TỔNG QUAN SẢN PHẨM (SRS)

## B1. Mục tiêu

Xây dựng ứng dụng quản lý nhân sự và thiết bị/tài sản thông thường, ưu tiên sử dụng trên điện thoại và máy tính bảng Android. Ứng dụng phải giúp đơn vị:
- Quản lý hồ sơ nhân sự có cấu trúc.
- Quản lý phòng ban, đơn vị, chức vụ và vị trí công tác.
- Quản lý danh mục thiết bị/tài sản, kho và số lượng.
- Ghi nhận nhập, xuất, bàn giao, thu hồi, điều chuyển và kiểm kê.
- Theo dõi tình trạng sử dụng, hỏng hóc, bảo trì và sửa chữa.
- Tra cứu, thống kê, lập báo cáo và xuất dữ liệu.
- Quản lý người dùng, vai trò, quyền hạn và nhật ký thao tác.
- Sao lưu và phục hồi dữ liệu.
- Có thể tích hợp AI cục bộ trong phạm vi được phê duyệt; AI không được tự quyết định nghiệp vụ hoặc tự sửa dữ liệu thật.

## B2. Đối tượng sử dụng

Các vai trò dưới đây là **mô hình đề xuất**, cần người dùng xác nhận trước khi khóa quyền chi tiết:
1. `ADMIN`: quản trị hệ thống, người dùng, cấu hình, sao lưu và toàn quyền nghiệp vụ.
2. `MANAGER`: xem báo cáo, xem dữ liệu theo phạm vi được giao, phê duyệt nghiệp vụ nếu đơn vị bật quy trình duyệt.
3. `DATA_ENTRY`: tạo và cập nhật hồ sơ, chứng từ theo phạm vi được cấp.
4. `VIEWER`: chỉ xem và tra cứu, không tạo/sửa/xóa.

Không mặc định mọi người dùng đều được xem toàn bộ hồ sơ nhân sự. Cần hỗ trợ giới hạn dữ liệu theo đơn vị/phạm vi nếu được xác nhận.

## B3. Phạm vi chức năng

### Trong phạm vi dự kiến
- Đăng nhập/đăng xuất và quản lý phiên.
- Trang tổng quan.
- Nhân sự.
- Đơn vị/phòng ban.
- Chức vụ/vị trí.
- Danh mục thiết bị/tài sản.
- Kho và giao dịch kho.
- Bàn giao/thu hồi thiết bị cho nhân sự hoặc đơn vị.
- Điều chuyển thiết bị.
- Kiểm kê và đối chiếu.
- Bảo trì/sửa chữa.
- Tệp đính kèm/tài liệu liên quan.
- Báo cáo, thống kê, tìm kiếm, lọc.
- Xuất Excel/PDF hoặc định dạng khác sau khi xác nhận.
- Người dùng, vai trò, nhật ký.
- Sao lưu/phục hồi.
- Cấu hình ứng dụng.

### Ngoài phạm vi cho đến khi có phê duyệt riêng
- Chấm công, tính lương, bảo hiểm, thuế thu nhập.
- Tuyển dụng trực tuyến và cổng ứng viên.
- Quản lý tài chính/kế toán đầy đủ, khấu hao kế toán.
- GPS theo dõi nhân viên hoặc thiết bị.
- Nhận diện khuôn mặt/sinh trắc học.
- Đồng bộ nhiều chi nhánh qua Internet.
- Tự động gửi email/SMS/Zalo.
- AI tự chấm điểm nhân viên hoặc tự ra quyết định nhân sự.
- Kết nối phần mềm bên thứ ba chưa được xác nhận.

## B4. Nền tảng và nguyên tắc vận hành

- Thiết bị phát triển hiện tại: máy Lenovo chạy Windows.
- IDE: VS Code.
- Tác nhân hỗ trợ viết mã: OpenCode.
- AI cục bộ dự kiến: Ollama + mô hình Qwen.
- Ứng dụng dự kiến: Flutter/Dart, ưu tiên Android phone/tablet.
- Lưu trữ dự kiến ban đầu: SQLite cục bộ trên thiết bị.
- Các lựa chọn công nghệ trên là **định hướng đề xuất**, phải kiểm tra môi trường và chốt trong `ENV`/`ARCH` trước khi tạo dự án.
- SQLite trên từng máy không tự động đồng bộ dữ liệu giữa các máy. Chế độ nhiều người dùng/nhiều thiết bị là `OPEN`, không được quảng cáo là đã có nếu chưa thiết kế máy chủ/đồng bộ.

## B5. Nguyên tắc dữ liệu

1. Dùng mã định danh nội bộ ổn định cho mọi bản ghi.
2. Mã nhân viên/mã thiết bị phải duy nhất trong phạm vi được xác định.
3. Không dùng tên làm khóa chính.
4. Có `created_at`, `updated_at` và thông tin người tạo/cập nhật khi khả thi.
5. Không xóa cứng dữ liệu nghiệp vụ đã phát sinh giao dịch; ưu tiên trạng thái ngừng hoạt động/soft delete và nhật ký.
6. Giao dịch kho phải có chứng từ và lịch sử; không sửa trực tiếp số tồn.
7. Tính tồn kho từ số dư đầu kỳ và các giao dịch hợp lệ, hoặc từ sổ kho được kiểm soát chặt chẽ.
8. Mọi thay đổi quan trọng phải có nhật ký.
9. Dữ liệu cá nhân chỉ được hiển thị cho vai trò có quyền.
10. Ngày giờ lưu theo quy tắc thống nhất; giao diện hiển thị múi giờ địa phương phù hợp.
11. Không tự đặt dữ liệu thật để minh họa. Dùng dữ liệu giả trong môi trường thử nghiệm.

---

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

# PHẦN D — ĐẶC TẢ GIAO DIỆN VÀ TRẢI NGHIỆM

## D1. Nguyên tắc chung
- Giao diện tiếng Việt.
- Hiển thị tốt trên điện thoại và máy tính bảng.
- Không đặt nút quan trọng quá sát nhau.
- Có nhãn cho trường nhập liệu; không chỉ dùng placeholder.
- Có xác nhận cho thao tác ảnh hưởng dữ liệu.
- Có trạng thái loading, empty, error, success.
- Không để lỗi kỹ thuật thô hiển thị cho người dùng cuối.
- Hỗ trợ bàn phím, cuộn và vùng an toàn màn hình.
- Màu sắc phải có tương phản đủ; không chỉ dùng màu để truyền đạt trạng thái.

## D2. Điều hướng đề xuất
Điện thoại: thanh điều hướng dưới hoặc menu phù hợp, tối đa các mục chính dễ truy cập.
Máy tính bảng: thanh điều hướng bên trái; vùng nội dung rộng; có thể dùng bố cục danh sách–chi tiết.
Các mục: Tổng quan, Nhân sự, Thiết bị, Kho, Bàn giao, Bảo trì, Báo cáo, Cài đặt. Chỉ hiển thị mục người dùng có quyền.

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

# PHẦN E — ĐẶC TẢ KỸ THUẬT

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

# PHẦN I — KẾ HOẠCH TRIỂN KHAI VÀ MÃ NHIỆM VỤ

## I1. Quy tắc chung cho mọi task

Mỗi task phải có phiếu:
- ID và tên.
- Mục tiêu.
- Tài liệu yêu cầu tham chiếu.
- Điều kiện đầu vào.
- Trạng thái Git trước khi làm.
- Danh sách tệp được phép tạo/sửa.
- Từng bước nhỏ.
- Lệnh thực hiện.
- Kiểm thử mục tiêu.
- Kiểm thử hồi quy.
- Kết quả mong đợi.
- Cách xử lý lỗi.
- Tiêu chí PASSED.
- Người dùng nghiệm thu.

Không sửa tệp ngoài danh sách nếu chưa xin phép.

## I2. Danh sách giai đoạn

### Giai đoạn 0 — `ENV`: Kiểm tra môi trường Lenovo
- `ENV-001`: Ghi nhận phiên bản Windows, kiến trúc CPU, RAM, dung lượng đĩa.
- `ENV-002`: Kiểm tra Git và trạng thái cài đặt.
- `ENV-003`: Kiểm tra VS Code và extension cần thiết.
- `ENV-004`: Kiểm tra Flutter SDK và Dart.
- `ENV-005`: Kiểm tra Android SDK, platform-tools, build-tools.
- `ENV-006`: Kiểm tra Java/JDK và biến môi trường.
- `ENV-007`: Kiểm tra thiết bị Android/emulator và kết nối USB nếu có.
- `ENV-008`: Kiểm tra OpenCode và phiên bản.
- `ENV-009`: Kiểm tra Ollama, model Qwen, RAM và phản hồi.
- `ENV-010`: Kiểm tra OpenCode kết nối đúng Ollama/model local.
- Cổng: báo cáo môi trường, không tự cài gì trước khi người dùng duyệt.

### Giai đoạn 1 — `PROJ`: Khởi tạo dự án
- `PROJ-001`: Xác nhận đường dẫn workspace riêng.
- `PROJ-002`: Khởi tạo Git repository.
- `PROJ-003`: Tạo Flutter project.
- `PROJ-004`: Tạo cấu trúc thư mục tối thiểu.
- `PROJ-005`: Tạo README và AGENTS.md.
- `PROJ-006`: Tạo quy tắc format/analyze.
- `PROJ-007`: Chạy ứng dụng mẫu trên Android.
- Cổng: build và chạy được ứng dụng khung; không ảnh hưởng dự án khác.

### Giai đoạn 2 — `CORE`: Nền tảng ứng dụng
- `CORE-001`: Khởi tạo entry point.
- `CORE-002`: Tạo app shell.
- `CORE-003`: Theme và ngôn ngữ tiếng Việt.
- `CORE-004`: Điều hướng.
- `CORE-005`: Layout responsive phone/tablet.
- `CORE-006`: Bộ xử lý lỗi.
- `CORE-007`: Logging không chứa bí mật.
- `CORE-008`: Shared widgets và trạng thái loading/empty/error.
- Cổng: chạy được app shell trên kích thước màn hình mục tiêu.

### Giai đoạn 3 — `DB`: Cơ sở dữ liệu
- `DB-001`: Chốt mô hình dữ liệu.
- `DB-002`: Chọn thư viện SQLite sau rà soát.
- `DB-003`: Tạo database bootstrap.
- `DB-004`: Tạo migration đầu tiên.
- `DB-005`: Tạo foreign key/index/check constraints.
- `DB-006`: Tạo database repositories cơ bản.
- `DB-007`: Unit test transaction/constraint.
- `DB-008`: Test migration và backup DB thử.
- Cổng: schema được duyệt và test DB đạt.

### Giai đoạn 4 — `AUTH`: Người dùng và phân quyền
- `AUTH-001`: Tạo bảng roles/permissions/users.
- `AUTH-002`: Dịch vụ băm và xác minh mật khẩu.
- `AUTH-003`: Màn hình đăng nhập.
- `AUTH-004`: Đăng xuất và phiên.
- `AUTH-005`: Kiểm tra quyền tại use case.
- `AUTH-006`: Quản lý tài khoản.
- `AUTH-007`: Kiểm thử quyền từng vai trò.
- Cổng: không thể truy cập trái quyền.

### Giai đoạn 5 — `ORG`: Cơ cấu tổ chức
- `ORG-001`: Repository đơn vị.
- `ORG-002`: Danh sách đơn vị.
- `ORG-003`: Tạo/sửa đơn vị.
- `ORG-004`: Chặn vòng lặp cây tổ chức.
- `ORG-005`: Repository chức vụ.
- `ORG-006`: Màn hình chức vụ.
- `ORG-007`: Test ràng buộc tham chiếu.
- Cổng: quản lý đơn vị/chức vụ ổn định.

### Giai đoạn 6 — `HR`: Nhân sự
- `HR-001`: Chốt trường hồ sơ.
- `HR-002`: Entity/model/validator nhân sự.
- `HR-003`: Repository nhân sự.
- `HR-004`: Danh sách, tìm kiếm, lọc.
- `HR-005`: Form tạo mới.
- `HR-006`: Chi tiết hồ sơ.
- `HR-007`: Cập nhật hồ sơ.
- `HR-008`: Trạng thái nhân sự.
- `HR-009`: Lịch sử công tác/thay đổi.
- `HR-010`: Test tích hợp luồng nhân sự.
- Cổng: FLOW-001 đạt.

### Giai đoạn 7 — `EQ`: Danh mục thiết bị
- `EQ-001`: Chốt mô hình thiết bị cá thể hay số lượng.
- `EQ-002`: Danh mục nhóm thiết bị.
- `EQ-003`: Entity/model/validator thiết bị.
- `EQ-004`: Repository thiết bị.
- `EQ-005`: Danh sách/tìm kiếm/lọc.
- `EQ-006`: Form tạo/sửa.
- `EQ-007`: Chi tiết và lịch sử.
- `EQ-008`: Test mã duy nhất và tham chiếu.
- Cổng: CRUD thiết bị đạt, chưa thay đổi tồn kho bằng chỉnh sửa trực tiếp.

### Giai đoạn 8 — `INV`: Kho và giao dịch
- `INV-001`: Chốt quy tắc đơn vị và số lượng.
- `INV-002`: Repository kho.
- `INV-003`: Màn hình kho.
- `INV-004`: Phiếu nhập.
- `INV-005`: Ghi sổ nhập trong transaction.
- `INV-006`: Phiếu xuất.
- `INV-007`: Kiểm tra không xuất vượt tồn.
- `INV-008`: Điều chuyển kho.
- `INV-009`: Thẻ kho.
- `INV-010`: Test FLOW-002, FLOW-005, FLOW-006.
- Cổng: giao dịch kho chính xác, không tồn âm.

### Giai đoạn 9 — `ASG`: Bàn giao/thu hồi
- `ASG-001`: Chốt quy tắc bàn giao thiết bị cá thể/số lượng.
- `ASG-002`: Repository bàn giao.
- `ASG-003`: Form bàn giao.
- `ASG-004`: Transaction cập nhật trạng thái/tồn.
- `ASG-005`: Form thu hồi.
- `ASG-006`: Kiểm tra tình trạng khi thu hồi.
- `ASG-007`: Lịch sử theo nhân sự/thiết bị.
- `ASG-008`: Test FLOW-003 và FLOW-004.
- Cổng: lịch sử giao nhận và tồn khớp.

### Giai đoạn 10 — `STK`: Kiểm kê
- `STK-001`: Tạo đợt kiểm kê.
- `STK-002`: Chốt số hệ thống tại thời điểm bắt đầu.
- `STK-003`: Nhập số thực tế.
- `STK-004`: Tính chênh lệch.
- `STK-005`: Quy trình xử lý chênh lệch.
- `STK-006`: Test FLOW-007.
- Cổng: không tự điều chỉnh tồn từ chênh lệch.

### Giai đoạn 11 — `MNT`: Bảo trì/sửa chữa
- `MNT-001`: Chốt danh sách trạng thái.
- `MNT-002`: Repository bảo trì.
- `MNT-003`: Tạo yêu cầu.
- `MNT-004`: Cập nhật xử lý.
- `MNT-005`: Lịch bảo trì.
- `MNT-006`: Lịch sử theo thiết bị.
- `MNT-007`: Test luồng bảo trì.
- Cổng: lịch sử đầy đủ, trạng thái hợp lệ.

### Giai đoạn 12 — `DOC`: Tài liệu đính kèm
- `DOC-001`: Chốt loại tệp/dung lượng.
- `DOC-002`: Dịch vụ lưu tệp cục bộ.
- `DOC-003`: Liên kết tệp với bản ghi.
- `DOC-004`: Quyền truy cập tệp.
- `DOC-005`: Test backup/restore tệp.
- Cổng: không mất tệp và không lộ tệp trái quyền.

### Giai đoạn 13 — `REP`: Báo cáo
- `REP-001`: Chốt danh sách báo cáo và cột.
- `REP-002`: Use case báo cáo nhân sự.
- `REP-003`: Use case báo cáo thiết bị.
- `REP-004`: Báo cáo nhập-xuất-tồn.
- `REP-005`: Báo cáo bàn giao/thu hồi.
- `REP-006`: Báo cáo kiểm kê/bảo trì.
- `REP-007`: Xuất Excel.
- `REP-008`: Xuất PDF.
- `REP-009`: Kiểm thử phân quyền báo cáo.
- Cổng: đối chiếu số liệu báo cáo với DB.

### Giai đoạn 14 — `BKP`: Sao lưu/phục hồi
- `BKP-001`: Thiết kế backup an toàn.
- `BKP-002`: Giao diện tạo backup.
- `BKP-003`: Kiểm tra backup.
- `BKP-004`: Giao diện phục hồi có xác nhận.
- `BKP-005`: Test phục hồi DB và tệp.
- Cổng: phục hồi thử nghiệm thành công.

### Giai đoạn 15 — `QA`: Kiểm thử tổng thể
- `QA-001`: Rà soát toàn bộ requirement traceability.
- `QA-002`: Chạy unit tests.
- `QA-003`: Chạy widget tests.
- `QA-004`: Chạy integration tests.
- `QA-005`: Regression toàn bộ luồng.
- `QA-006`: Test Android phone.
- `QA-007`: Test Android tablet.
- `QA-008`: Test dữ liệu lớn và hiệu năng.
- `QA-009`: Test lỗi/khôi phục.
- `QA-010`: Kiểm tra bảo mật và phân quyền.
- Cổng: không còn lỗi nghiêm trọng; có biên bản test.

### Giai đoạn 16 — `REL`: Đóng gói phát hành
- `REL-001`: Chốt tên ứng dụng/package ID.
- `REL-002`: Chuẩn bị icon/splash.
- `REL-003`: Cấu hình build.
- `REL-004`: Build APK debug.
- `REL-005`: Cài đặt và kiểm thử APK debug.
- `REL-006`: Chuẩn bị ký release sau khi người dùng duyệt.
- `REL-007`: Build APK release.
- `REL-008`: Kiểm tra checksum, version và cài đặt sạch/nâng cấp.
- `REL-009`: Bàn giao APK và hướng dẫn.
- Cổng: không phát hành nếu QA chưa đạt và người dùng chưa duyệt.

### Giai đoạn 17 — `AI`: Tự động hóa hỗ trợ phát triển
- `AI-001`: Kiểm chứng Ollama local.
- `AI-002`: Kiểm chứng OpenCode gọi đúng model local.
- `AI-003`: Thiết kế định dạng task manifest.
- `AI-004`: Thiết kế status.json và dashboard.
- `AI-005`: Tạo báo cáo task tự động.
- `AI-006`: Thêm kiểm tra allowlist tệp.
- `AI-007`: Thêm giới hạn vòng sửa và timeout.
- `AI-008`: Thử nghiệm điều phối trên task không phá hủy.
- `AI-009`: Kiểm thử dừng khẩn cấp và phục hồi.
- Cổng: chỉ bật tự động hóa sau khi rào chắn đã được kiểm thử.

---

# PHẦN J — MẪU PHIẾU TASK CHI TIẾT

Mọi task trong danh sách phải được mở rộng theo mẫu này trước khi giao OpenCode. Không chỉ dựa vào tên task.

```text
TASK ID:
TASK NAME:
PHASE:
STATUS: NOT_STARTED / IN_PROGRESS / BLOCKED / PASSED / APPROVED

1. MỤC TIÊU
- Kết quả chức năng/kỹ thuật cần đạt.

2. TÀI LIỆU THAM CHIẾU
- Requirement ID:
- Business rule:
- Database table:
- Screen ID:

3. ĐIỀU KIỆN ĐẦU VÀO
- Task phụ thuộc:
- Môi trường:
- Dữ liệu thử:
- Checkpoint Git:

4. PHẠM VI TỆP
- Được phép tạo:
- Được phép sửa:
- Không được sửa:

5. CÁC BƯỚC NHỎ
- Bước 1:
- Bước 2:
- Bước 3:
- Bước 4:
Mỗi bước phải nêu thao tác và kết quả cần quan sát.

6. KIỂM THỬ
- Unit:
- Widget:
- Integration:
- Regression:
- Manual:

7. LỆNH
- Ghi chính xác lệnh, chạy từng lệnh một.
- Ghi exit code và phần output quan trọng.

8. KẾT QUẢ MONG ĐỢI
- Mô tả có thể kiểm chứng.

9. XỬ LÝ LỖI
- Ghi lỗi nguyên văn.
- Phân loại nguyên nhân.
- Sửa tối đa 3 lần.
- Chạy lại test thất bại sau mỗi lần sửa.
- Không đạt: BLOCKED.

10. NGHIỆM THU
- Acceptance criteria:
- Evidence:
- Trạng thái PASSED:
- Người dùng APPROVED:
```

---

# PHẦN K — QUẢN LÝ TIẾN ĐỘ

## K1. Tệp tiến độ

- `progress/status.json`: dữ liệu trạng thái có cấu trúc.
- `progress/DASHBOARD.md`: bản tóm tắt cho người dùng.
- `progress/TODO.md`: nhiệm vụ chưa bắt đầu.
- `progress/IN_PROGRESS.md`: nhiệm vụ đang làm.
- `progress/COMPLETED.md`: nhiệm vụ PASSED/APPROVED, ghi rõ hai trạng thái.
- `progress/BLOCKED.md`: nhiệm vụ bị chặn và lý do.
- `progress/BUGS.md`: lỗi, mức độ, nguyên nhân, trạng thái.
- `progress/TEST_RESULTS.md`: lệnh, thời gian, exit code, kết quả, task ID.

## K2. Mẫu status.json

```json
{
  "project": "QUAN_LY_NHAN_SU_THIET_BI",
  "document_version": "1.0",
  "overall_status": "not_started",
  "current_task": "ENV-001",
  "updated_at": null,
  "tasks": [
    {
      "id": "ENV-001",
      "title": "Ghi nhận Windows và kiến trúc máy Lenovo",
      "status": "not_started",
      "attempts": 0,
      "tests": [],
      "evidence": [],
      "blocked_reason": null
    }
  ]
}
```

Không ghi `PASSED` nếu không có bằng chứng kiểm thử. Không ghi `APPROVED` nếu người dùng chưa nghiệm thu.

## K3. Báo cáo sau mỗi task

```text
TASK:
KẾT QUẢ: PASSED / BLOCKED / FAILED
TÓM TẮT:
TỆP ĐÃ TẠO:
TỆP ĐÃ SỬA:
TỆP KHÔNG ĐƯỢC PHÉP NHƯNG BỊ ẢNH HƯỞNG:
CHECKPOINT/COMMIT:
LỆNH ĐÃ CHẠY:
EXIT CODE:
KIỂM THỬ:
KẾT QUẢ MONG ĐỢI:
KẾT QUẢ THỰC TẾ:
LỖI:
SỐ LẦN SỬA:
RỦI RO/CÒN TỒN TẠI:
CẦN NGƯỜI DÙNG QUYẾT ĐỊNH:
TASK TIẾP THEO:
```

---

# PHẦN L — CÁC QUYẾT ĐỊNH CÒN CHỜ NGƯỜI DÙNG XÁC NHẬN

OpenCode phải tạo danh sách câu hỏi, không tự chọn thay người dùng.

1. **Mô hình sử dụng:** một thiết bị độc lập hay nhiều điện thoại/máy tính bảng cùng dùng chung dữ liệu?
2. **Lưu trữ:** chỉ lưu cục bộ, hay cần máy chủ LAN/cloud? Nếu có đồng bộ, ai quản trị máy chủ?
3. **Nền tảng phát hành:** chỉ Android hay cần Windows desktop?
4. **Đăng nhập:** tài khoản/mật khẩu nội bộ, hay không yêu cầu đăng nhập ở bản đầu?
5. **Vai trò:** có đúng 4 vai trò ADMIN/MANAGER/DATA_ENTRY/VIEWER không? Có cần quyền theo phòng ban?
6. **Trường hồ sơ nhân sự:** trường nào bắt buộc, trường nào không thu thập?
7. **Trạng thái nhân sự:** danh sách trạng thái chính thức và quy tắc chuyển trạng thái?
8. **Thiết bị:** quản lý từng tài sản riêng theo mã/serial hay quản lý số lượng theo lô, hay kết hợp cả hai?
9. **Mã tài sản:** quy tắc mã hóa, có dùng mã có sẵn không?
10. **Kho:** có bao nhiêu kho, có kho con/địa điểm lưu trữ không?
11. **Đơn vị tính:** có cần số lẻ hay chỉ số nguyên?
12. **Phê duyệt:** nhập/xuất/điều chuyển/bàn giao/điều chỉnh có cần người duyệt không?
13. **Biên bản:** có mẫu biên bản bàn giao/thu hồi/kiểm kê sẵn cần tái tạo không?
14. **Báo cáo:** mẫu Excel/PDF có sẵn hay dùng mẫu mặc định?
15. **Tệp đính kèm:** loại tệp và giới hạn dung lượng?
16. **Sao lưu:** sao lưu thủ công hay tự động; lưu ở đâu; giữ bao nhiêu bản?
17. **Dữ liệu ban đầu:** nhập từ Excel hiện có hay nhập thủ công?
18. **Quy mô:** khoảng bao nhiêu nhân sự, thiết bị, giao dịch mỗi năm?
19. **Giao diện:** tên ứng dụng, logo, màu sắc, tên đơn vị?
20. **AI trong ứng dụng:** chỉ hỗ trợ tra cứu/tóm tắt hay có tính năng khác? Không tự động ra quyết định nhân sự.

Trước khi người dùng trả lời, có thể làm các bước kiểm tra môi trường và dựng khung không chứa quyết định nghiệp vụ; không được khóa schema hoặc phát triển sâu các quy trình đang phụ thuộc câu trả lời.

---

# PHẦN M — ĐIỀU KIỆN BÀN GIAO CUỐI CÙNG

Sản phẩm chỉ được coi là đủ điều kiện bàn giao khi:
- Các requirement đã được truy vết tới task và test.
- Các chức năng được phê duyệt đã triển khai.
- Các luồng tích hợp bắt buộc đạt.
- Không còn lỗi nghiêm trọng/chặn phát hành.
- Quyền truy cập đã được kiểm thử.
- Backup và restore đã được kiểm thử.
- APK cài và chạy trên thiết bị Android mục tiêu.
- Giao diện đã được kiểm tra cả điện thoại và máy tính bảng.
- Có hướng dẫn sử dụng, ghi chú phiên bản và danh sách giới hạn còn lại.
- Có mã nguồn, hướng dẫn build, APK và thông tin checksum theo phạm vi bàn giao.
- Người dùng nghiệm thu.

---

# PHẦN N — LỆNH KHỞI ĐỘNG DÀNH CHO OPENCODE

Sau khi người dùng đặt tệp này trong thư mục gốc workspace, hãy gửi cho OpenCode chỉ thị sau:

> Đọc toàn bộ tệp `MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md`. Đây là hồ sơ nguồn của dự án `QUAN_LY_NHAN_SU_THIET_BI`. Chưa được viết mã hoặc cài đặt/nâng cấp bất kỳ công cụ nào. Bắt đầu đúng `ENV-001`: kiểm tra Windows, kiến trúc CPU, RAM và dung lượng ổ đĩa. Chỉ chạy một lệnh mỗi lượt, giải thích mục đích trước khi chạy và chờ người dùng cung cấp kết quả. Không sửa/xóa tệp. Sau khi có kết quả, lập báo cáo ENV-001 theo mẫu tại Phần J và K. Không tự chuyển sang ENV-002 khi chưa được người dùng cho phép. Bảo vệ tuyệt đối các dự án AI-DOCUMENT V7/V9/V10, bản sao lưu và dự án cũ. Nếu nội dung nào chưa rõ hoặc mâu thuẫn, đánh dấu OPEN/BLOCKED và hỏi người dùng; không suy đoán.

---

# PHẦN O — GHI CHÚ VỀ MỨC ĐỘ HOÀN THIỆN

Tệp này là hồ sơ tổng thể hợp nhất để VS Code/OpenCode hiểu mục tiêu, phạm vi, kiến trúc dự kiến, mô hình dữ liệu ban đầu, quy tắc nghiệp vụ, kiểm thử và trình tự triển khai.

Đây **không phải giấy phép để AI tự quyết định các mục đang OPEN**. Các quyết định về mô hình nhiều thiết bị, đồng bộ, quy trình phê duyệt, trường nhân sự chính thức, cách quản lý tài sản cá thể/số lượng, biểu mẫu và báo cáo phải được người dùng xác nhận trước khi triển khai sâu.

Khi một quyết định được xác nhận:
1. Cập nhật phần L.
2. Cập nhật các phần SRS/DB/UI/Business Rules liên quan.
3. Cập nhật task và test bị ảnh hưởng.
4. Ghi phiên bản hồ sơ và ngày cập nhật.
5. Chỉ sau đó mới giao OpenCode thực hiện.

**Kết thúc hồ sơ.**
