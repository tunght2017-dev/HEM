# HEM — SYSTEM ARCHITECTURE

- Mã: HEM-ARCH-001
- Phiên bản: 1.0
- Trạng thái: DRAFT

## 1. Mục tiêu

Xây dựng ứng dụng quản lý nhân sự và thiết bị theo hướng offline-first, bảo vệ dữ liệu, dễ kiểm thử và mở rộng.

## 2. Công nghệ dự kiến

| Thành phần | Công nghệ | Trạng thái |
|---|---|---|
| Ngôn ngữ | Dart | Chưa xác minh |
| Framework | Flutter | Chưa xác minh |
| Giao diện | Material 3 | Dự kiến |
| State management | Riverpod | Dự kiến |
| Điều hướng | GoRouter | Dự kiến |
| Database | SQLite | Dự kiến |
| Kiểm thử | flutter_test | Chưa xác minh |
| Xuất báo cáo | Excel/PDF | Chưa chọn thư viện |

Chưa cài đặt công cụ trước khi hoàn thành kiểm tra môi trường P00.

## 3. Kiến trúc phân lớp

### Presentation
- Màn hình và widget.
- Form nhập liệu.
- Điều hướng.
- Trạng thái giao diện.
- Hiển thị kết quả và lỗi.
- Không chứa SQL.

### Application
- Điều phối use case.
- Kiểm tra quyền.
- Kiểm tra đầu vào.
- Điều phối transaction.

### Domain
- Entity.
- Business rule.
- Repository interface.
- Validation.
- Domain exception.
- Không phụ thuộc Flutter hoặc SQLite.

### Data
- Repository implementation.
- DAO.
- Model dữ liệu.
- Database migration.

### Infrastructure
- Backup và restore.
- File system.
- Import và export.
- Logging.
- Secure storage.

## 4. Luồng dữ liệu

Luồng đọc:

UI → State management → Use case → Repository → DAO → SQLite.

Luồng ghi:

UI → Validation → Use case → Kiểm tra quyền → Business rule → Repository → Transaction → SQLite.

Kết quả phải được trả về UI. Không báo thành công nếu thao tác lưu thất bại.

## 5. Cấu trúc source dự kiến

lib/
  main.dart
  app/
    app.dart
    router.dart
    providers.dart
  core/
    constants/
    errors/
    utils/
    database/
    security/
    widgets/
  shared/
    models/
    widgets/
  features/
    auth/
    dashboard/
    organization/
    employees/
    equipment/
    inventory/
    assignments/
    returns/
    maintenance/
    reports/
    backup/
    audit/
    settings/
test/
integration_test/
android/
pubspec.yaml

Đây là cấu trúc mục tiêu, chưa phải source code đã tạo.

## 6. Quy tắc module

Mỗi module được tổ chức theo ba lớp:

- data: datasources, models, repositories.
- domain: entities, repositories, usecases.
- presentation: providers, pages, widgets.

Chỉ tạo file khi có chức năng cụ thể.

## 7. Quy tắc cơ sở dữ liệu

- SQLite là nguồn dữ liệu chính thức của ứng dụng.
- Mọi thay đổi cấu trúc phải có migration và tăng schema version.
- Bật và kiểm tra foreign key.
- Tạo index cho các trường thường xuyên tìm kiếm, lọc và liên kết.
- Không xóa lịch sử nghiệp vụ khi nhân viên hoặc thiết bị ngừng sử dụng.
- Kiểm tra tính toàn vẹn dữ liệu sau các thao tác quan trọng.
- Repository là lớp truy cập dữ liệu; giao diện không truy cập DAO trực tiếp.

## 8. Quy tắc giao dịch nghiệp vụ

Các nghiệp vụ sau phải thực hiện trong transaction:

- Nhập thiết bị hoặc hàng tồn kho.
- Xuất, điều chuyển và điều chỉnh tồn kho.
- Bàn giao thiết bị cho nhân viên.
- Thu hồi và trả thiết bị.
- Ghi nhận bảo trì làm thay đổi trạng thái thiết bị.
- Khôi phục dữ liệu từ bản sao lưu.

Nếu một bước thất bại, toàn bộ transaction phải rollback.
Không được để số lượng tồn kho và lịch sử giao dịch sai lệch.
Không cho phép tồn kho âm hoặc trả vượt số lượng đang được bàn giao.

## 9. Quy tắc trạng thái giao diện

Mọi màn hình phải xử lý đầy đủ các trạng thái:

- Loading: đang tải dữ liệu.
- Success: tải hoặc lưu thành công.
- Empty: chưa có dữ liệu.
- Error: xảy ra lỗi.

Cơ sở dữ liệu là nguồn dữ liệu chính thức.
Sau khi ghi dữ liệu, giao diện phải đọc lại dữ liệu cần thiết.
Không thông báo thành công nếu thao tác lưu chưa hoàn tất.

## 10. Quy tắc bảo mật

- Không lưu mật khẩu dưới dạng văn bản thuần.
- Không ghi mật khẩu, token hoặc dữ liệu bí mật vào log.
- Kiểm tra quyền tại tầng nghiệp vụ, không chỉ ẩn nút trên giao diện.
- Không đưa khóa bí mật cố định vào source code.
- Bản sao lưu phải được kiểm tra trước khi cho phép khôi phục.
- Không tự động gửi dữ liệu nhân sự lên dịch vụ AI hoặc máy chủ bên ngoài.

Các thuật toán băm mật khẩu và giải pháp lưu trữ bí mật
chỉ được chốt sau khi kiểm tra khả năng tương thích Android.

## 11. Phân loại lỗi

Ứng dụng phải phân loại lỗi để xử lý và hiển thị phù hợp:

- Validation error: dữ liệu đầu vào không hợp lệ.
- Permission error: tài khoản không có quyền thực hiện.
- Database error: lỗi truy vấn hoặc ghi dữ liệu.
- File error: lỗi đọc, ghi hoặc truy cập tệp.
- Backup/Restore error: lỗi sao lưu hoặc khôi phục.
- Unexpected error: lỗi ngoài dự kiến.

Nguyên tắc xử lý:

- Không để ứng dụng tự thoát khi gặp lỗi nghiệp vụ thông thường.
- Hiển thị thông báo tiếng Việt dễ hiểu.
- Không hiển thị thông tin bí mật hoặc thông tin kỹ thuật nhạy cảm.
- Ghi log phục vụ kiểm tra nhưng không chứa mật khẩu hoặc token.
- Không báo thành công khi thao tác thất bại.

## 12. Chiến lược kiểm thử

Ứng dụng phải có các nhóm kiểm thử sau:

- Unit test: kiểm tra logic nghiệp vụ độc lập.
- Repository test: kiểm tra việc đọc và ghi dữ liệu.
- Migration test: kiểm tra nâng cấp cấu trúc cơ sở dữ liệu.
- Widget test: kiểm tra thành phần giao diện.
- Integration test: kiểm tra luồng nghiệp vụ xuyên suốt.
- Regression test: bảo đảm chức năng cũ không bị hỏng sau khi cập nhật.

Các nghiệp vụ tồn kho, bàn giao, trả thiết bị và khôi phục dữ liệu
phải có kiểm thử cả trường hợp thành công và thất bại.

## 13. Quy tắc phụ thuộc giữa các tầng

- Domain không phụ thuộc Presentation, Data hoặc Infrastructure.
- Presentation không truy cập trực tiếp DAO hoặc SQLite.
- Application điều phối các use case và luồng nghiệp vụ.
- Data triển khai các repository interface được định nghĩa ở Domain.
- Infrastructure cung cấp các dịch vụ kỹ thuật dùng chung.
- Không tạo vòng phụ thuộc giữa các module.
- Không đưa logic nghiệp vụ quan trọng vào widget giao diện.

## 14. Yêu cầu kiểm tra môi trường

Trước khi tạo source code hoặc cài đặt công cụ,
phải hoàn thành kiểm tra môi trường P00:

- Xác minh Flutter và Dart.
- Xác minh Android SDK và các platform cần thiết.
- Xác minh Gradle và Android Gradle Plugin tương thích.
- Xác minh JDK và khả năng biên dịch Android.
- Xác minh khả năng tạo và ký APK trên thiết bị.
- Xác định giới hạn thực tế của Termux và kiến trúc ARM64.

Không tự ý thay đổi PATH, JDK, SDK hoặc cấu hình của dự án khác.
Không cài đặt hoặc gỡ bỏ công cụ trước khi có kết quả kiểm tra
và được người dùng chấp thuận.

## 15. Trạng thái và giới hạn hiện tại

Trạng thái tài liệu: DRAFT.

- Kiến trúc mới là thiết kế đề xuất.
- Flutter và Dart chưa được xác nhận tương thích đầy đủ.
- Quy trình build APK chưa được xác minh.
- Source code HEM chưa được tạo.
- Chưa có APK HEM được tạo.
- Các lựa chọn công nghệ chưa kiểm chứng phải giữ trạng thái OPEN.

Chỉ chuyển sang triển khai sau khi hoàn thành tài liệu,
kiểm tra môi trường P00 và được người dùng chấp thuận.

