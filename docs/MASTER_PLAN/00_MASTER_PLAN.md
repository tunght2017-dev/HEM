# HEM — MASTER PLAN

- Tên dự án: HEM (Human & Equipment Management)
- Phiên bản hồ sơ: 1.0
- Nền tảng mục tiêu: Android
- Thiết bị mục tiêu: HONOR MagicPad 3
- Framework dự kiến: Flutter
- Ngôn ngữ: Dart
- Cơ sở dữ liệu: SQLite
- Kiến trúc: Feature-first, Repository, Domain-driven separation
- State management dự kiến: Riverpod
- Điều hướng dự kiến: GoRouter
- Chế độ hoạt động: Offline-first
- Ngôn ngữ giao diện: Tiếng Việt

## 1. Mục tiêu

Xây dựng ứng dụng quản lý nhân sự, phòng ban, thiết bị, kho, cấp phát, thu hồi, bảo trì, báo cáo và sao lưu dữ liệu.

Ứng dụng phải hoạt động ngoại tuyến, lưu dữ liệu cục bộ, có phân quyền và nhật ký thao tác.

## 2. Nguyên tắc bắt buộc

1. HEM là dự án mới, độc lập.
2. Không sử dụng hoặc sửa mã nguồn AI-DOCUMENT-ANDROID.
3. Không ảnh hưởng AI-DOCUMENT, V7, V9 và dữ liệu cũ.
4. Không cài đặt hoặc nâng cấp công cụ trước khi kiểm tra tương thích.
5. Không xóa dữ liệu khi chưa có bản sao lưu và phê duyệt.
6. Không ghi mật khẩu dạng văn bản.
7. Không gửi dữ liệu nhân sự lên dịch vụ AI bên ngoài.
8. Giao diện không truy cập SQLite trực tiếp.
9. Nghiệp vụ kho, cấp phát và thu hồi phải có transaction.
10. Không cho phép tồn kho âm.
11. Không cho phép thu hồi vượt số lượng chưa thu hồi.
12. Không xóa lịch sử nghiệp vụ.
13. Không bỏ qua hoặc vô hiệu hóa bài kiểm thử để đạt PASS.
14. Không phát hành APK khi chưa đạt tiêu chí nghiệm thu.

## 3. Phạm vi chức năng

- Tài khoản, đăng nhập, vai trò và quyền hạn.
- Dashboard.
- Phòng ban và chức vụ.
- Hồ sơ nhân viên và lịch sử công tác.
- Danh mục thiết bị.
- Kho và tồn kho.
- Nhập kho, xuất kho, điều chỉnh kho.
- Cấp phát thiết bị cho nhân viên.
- Thu hồi thiết bị.
- Bảo trì và sửa chữa.
- Báo cáo và thống kê.
- Xuất Excel và PDF.
- Sao lưu và phục hồi.
- Nhật ký hoạt động.
- Cài đặt ứng dụng.
- AI cục bộ là chức năng tùy chọn, triển khai sau cùng.

## 4. Kiến trúc

Presentation:
Screens, Widgets, Controllers, Providers.

Domain:
Entities, Repository Contracts, Business Services, Use Cases.

Data:
Models, Data Sources, Repository Implementations.

Infrastructure:
SQLite, File Storage, Backup, Export, Security.

Không đặt câu SQL trong Widget hoặc giao diện.
Không đặt nghiệp vụ quan trọng trong Widget.
Mọi thao tác dữ liệu phải đi qua Repository và lớp nghiệp vụ phù hợp.

## 5. Lộ trình

- P00_ENV: Kiểm tra môi trường.
- P01_PROJ: Kiểm tra workspace và bảo toàn dữ liệu.
- P02_CORE: Khởi tạo ứng dụng, theme, router, xử lý lỗi.
- P03_DB: SQLite, schema, migration, seed.
- P04_AUTH: Tài khoản và phân quyền.
- P05_ORG: Phòng ban và chức vụ.
- P06_HR: Nhân sự.
- P07_EQ: Thiết bị.
- P08_INV: Kho.
- P09_ASG: Cấp phát.
- P10_STK: Thu hồi.
- P11_MNT: Bảo trì.
- P12_REP: Báo cáo và xuất file.
- P13_BKP: Sao lưu và phục hồi.
- P14_QA: Kiểm thử và hồi quy.
- P15_REL: Build, ký và kiểm tra APK.
- P16_AI: Tích hợp AI cục bộ tùy chọn.

Không chuyển giai đoạn khi giai đoạn trước chưa được nghiệm thu.

## 6. Tiêu chuẩn chất lượng

Mỗi giai đoạn phải có:
- Danh sách file tạo mới và sửa đổi.
- Class và function.
- Mô tả đầu vào, đầu ra.
- Quy tắc nghiệp vụ.
- Lệnh thực thi.
- Unit test.
- Integration test nếu phù hợp.
- Kết quả mong đợi.
- Điều kiện PASS/FAIL.
- Backup và phương án rollback.
- Báo cáo thực hiện.

Các kiểm tra cơ bản:
- dart format
- flutter analyze
- flutter test
- Integration tests theo từng chức năng.

Không tuyên bố PASS nếu chưa có bằng chứng chạy kiểm thử.

## 7. Quy tắc OpenCode

OpenCode phải đọc hồ sơ thiết kế trước khi thực hiện.
Chỉ làm việc trong thư mục HEM.
Không tự ý thay đổi kiến trúc, schema hoặc phạm vi.
Không cài/gỡ công cụ hệ thống khi chưa được phê duyệt.
Không sửa dự án khác.
Không xóa dữ liệu.
Tối đa ba lần thử cho cùng một hướng sửa lỗi; sau đó dừng và báo cáo.

## 8. Điều kiện phát hành

- Chức năng P0 hoàn thành.
- Kiểm thử bắt buộc PASS.
- Không còn lỗi analyzer.
- Database integrity đạt.
- Backup/restore được kiểm chứng.
- APK có chữ ký hợp lệ.
- Ứng dụng cài đặt và chạy trên thiết bị mục tiêu.
- Dữ liệu tồn tại sau khi đóng và mở lại ứng dụng.
- Chức năng cốt lõi hoạt động khi tắt Internet.

## 9. Trạng thái hiện tại

- Dự án HEM: mới hoàn toàn.
- Thư mục hồ sơ: đã tạo.
- Tài liệu tổng thể: đang khởi tạo.
- Flutter/Dart: chưa xác minh cài đặt.
- Android build toolchain: chưa nghiệm thu.
- Source code ứng dụng: chưa tạo.
- APK HEM: chưa tạo.

Mọi trạng thái phải được cập nhật dựa trên kết quả thực tế, không suy đoán.
