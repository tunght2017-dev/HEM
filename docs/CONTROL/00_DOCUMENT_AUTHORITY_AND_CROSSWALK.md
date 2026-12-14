# 00 – THỨ BẬC TÀI LIỆU, NGUỒN SỰ THẬT VÀ ĐỐI CHIẾU HEM

**Phiên bản:** 1.0 – bản bổ sung đề xuất  
**Trạng thái:** DRAFT – chờ chủ dự án duyệt  
**Phạm vi:** dự án `~/HEM` trên HONOR MagicPad 3 / Termux ARM64.

## 1. Hai tài liệu nguồn được lưu nguyên trạng
1. `docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` – hồ sơ tổng thể, SRS, chức năng, UI, kiến trúc, mô hình logic DB, quy tắc nghiệp vụ, kiểm thử, task phases, tiến độ, quyết định mở.
2. `docs/SOURCE_BASELINE/Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` – kế hoạch triển khai phiên bản 1.1, 46 trang, có 112 mã nhiệm vụ được trích lập thành danh mục tại `docs/EXECUTION/01_TASK_CATALOG_112_TASKS.md`.

Hai file trên là tài liệu căn cứ báo cáo tiến độ; không sửa trực tiếp. Mọi điều chỉnh được ghi trong tài liệu bổ sung hoặc change request có phiên bản.

## 2. Thứ bậc khi có mâu thuẫn
Không có tài liệu nào được phép âm thầm ghi đè quyết định đã xác nhận. Áp dụng thứ tự:
1. Quyết định CONFIRMED mới nhất do người dùng xác nhận rõ ràng, có ngày và phạm vi.
2. Hai tài liệu nguồn được lưu tại `SOURCE_BASELINE`, trong phần không bị quyết định mới thay thế.
3. 34 tài liệu HEM hiện có tại `MASTER_PLAN`, `PHASES`, `ACCEPTANCE` – chúng là bản khung đã được tạo, cần đối chiếu với nguồn.
4. Tài liệu bổ sung trong gói này – chỉ là bản triển khai hóa và bản điều chỉnh môi trường, chưa tự có hiệu lực cho quyết định OPEN.
5. Mã nguồn, suy luận OpenCode, đề xuất AI – không có quyền thay đổi yêu cầu.

Nếu phát hiện xung đột: dừng task bị ảnh hưởng; ghi ID, hai trích dẫn, ảnh hưởng DB/UI/test, các lựa chọn và câu hỏi cần chủ dự án quyết định.

## 3. Đối chiếu 34 tài liệu hiện có với nguồn
| Nhóm tài liệu hiện có | Nội dung khung | Bổ sung bắt buộc để triển khai |
|---|---|---|
| MASTER_PLAN 00–02 | mục tiêu, SRS, kiến trúc | task ID, cấu trúc file, dependency, cấu hình Termux, cổng kỹ thuật |
| MASTER_PLAN 03 | database design | data dictionary, quan hệ, constraint, migration, indexes, transaction, test |
| MASTER_PLAN 04 | security/permissions | permission matrix theo hành động, hash policy, session, privacy, audit |
| MASTER_PLAN 05 | UI/UX | screen ID, fields, actions, validation, loading/empty/error, responsive rules |
| MASTER_PLAN 06 | backup/recovery | format, atomicity, integrity, restore staging, attachment consistency |
| MASTER_PLAN 07 | test strategy | test case ID, fixture, expected/actual, evidence, regression |
| MASTER_PLAN 08 | OpenCode contract | task allowlist, stop conditions, command audit, approval gates |
| MASTER_PLAN 09 | decision log | giữ nguyên OPEN/CONFIRMED; bổ sung mapping với câu hỏi nguồn |
| MASTER_PLAN 10 | traceability | mapping FR → BR → DB → screen → task → test → evidence |
| MASTER_PLAN 11 | release | build/sign/upgrade/rollback checklist |
| PHASES P00–P16 | phase outline | map sang 112 task nguồn, không tự đánh dấu DONE |
| ACCEPTANCE AC01–AC05 | tiêu chí nghiệm thu khung | tiêu chí định lượng và bằng chứng theo từng cổng |

## 4. Phân biệt các trạng thái
- `CONFIRMED`: người dùng xác nhận rõ.
- `PROPOSED`: nguồn hoặc kỹ sư đề xuất, chưa được duyệt.
- `OPEN`: thiếu quyết định hoặc thông tin.
- `BLOCKED`: không thể tiếp tục task phụ thuộc.
- `NOT_STARTED`, `IN_PROGRESS`, `PASSED`, `FAILED`: trạng thái thực thi task.
- `APPROVED`: chỉ người dùng được quyền xác nhận nghiệm thu.
`PASSED` không đồng nghĩa `APPROVED`.

## 5. Mức chi tiết và giới hạn
Kế hoạch DOCX nguồn đã có task ID, mục tiêu, điều kiện đầu vào, danh sách tệp, bước thực hiện, test, điều kiện đạt và điều kiện dừng cho từng task. Danh mục 112 task trong gói này là chỉ mục; **phiếu chi tiết chính thức vẫn phải đối chiếu trang tương ứng trong DOCX nguồn trước khi chạy**. Không suy đoán các tên file bị lỗi trích xuất hoặc khác biệt giữa hai hồ sơ.

## 6. Những thay đổi môi trường bắt buộc
Nguồn gốc mô tả Lenovo/Windows/PowerShell/VS Code. HEM thực tế hiện làm trên Android 17 / ARM64 / Termux:
- thiết bị: HONOR CGA-W00, API 37, ABI `arm64-v8a`;
- Java 25.0.3, `javac` 25.0.3, Gradle 9.6.0 đã chạy thành công khi phiên shell đặt `JAVA_HOME=$PREFIX/lib/jvm/java-25-openjdk`;
- Flutter, Dart, adb, sdkmanager chưa có;
- `ANDROID_HOME` và `ANDROID_SDK_ROOT` chưa khai báo;
- SDK ở `~/AI-DOCUMENT-ANDROID/sdk` thuộc dự án khác, không được coi là SDK HEM hoặc sửa;
- HEM hiện mới có `docs`, chưa có source code.
Do đó mọi chỉ thị PowerShell/Windows phải được thay bằng lệnh Termux tương đương và kiểm chứng. Không tự tuyên bố Flutter build APK trực tiếp trên Termux khả thi trước khi có thử nghiệm riêng được duyệt.

## 7. Không được làm
Không xóa/ghi đè 34 file hiện có; không đổi D-001…D-010; không cài package/toolchain; không sửa dự án ngoài `~/HEM`; không tạo dữ liệu thật; không bật cloud AI; không build/release/sign APK khi chưa qua cổng.
