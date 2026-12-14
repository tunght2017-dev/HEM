# 02 – ĐIỀU CHỈNH MÔI TRƯỜNG LENOVO/WINDOWS SANG HONOR MAGICPAD / TERMUX

**Nguồn:** kết quả kiểm tra do chủ dự án cung cấp trong cuộc trò chuyện.  
**Trạng thái:** môi trường hiện trạng đã kiểm tra; Flutter build chưa được xác minh.

## 1. Hiện trạng đã có bằng chứng
| Hạng mục | Kết quả |
|---|---|
| Thiết bị | HONOR CGA-W00 |
| Android | 17, API 37 |
| ABI | arm64-v8a |
| Java mặc định trong lần kiểm tra đầu | Java 21.0.11 gây ProtoLogNative khi gọi javac/Gradle |
| Java 25 | 25.0.3; java, javac chạy |
| Gradle | 9.6.0; chạy với Java 25.0.3 |
| Flutter/Dart | chưa có |
| adb/sdkmanager | chưa có |
| ANDROID_HOME/ANDROID_SDK_ROOT | chưa khai báo |
| SDK khác | `~/AI-DOCUMENT-ANDROID/sdk` có platforms android-35 và android-37.0; thuộc dự án khác |
| Dự án HEM | `~/HEM/docs`, chưa có source |
| Dung lượng trống | khoảng 95 GB tại thời điểm kiểm tra |

## 2. Ràng buộc kỹ thuật
1. Mọi lệnh phải là Termux/Android-compatible; không dùng PowerShell, Windows path hoặc giả định có PC.
2. Không thay đổi Java mặc định toàn Termux. Nếu task được duyệt dùng Java 25, chỉ export `JAVA_HOME` và `PATH` trong phiên shell/task.
3. Không trỏ `ANDROID_HOME` sang `AI-DOCUMENT-ANDROID/sdk`.
4. Không cài Flutter/Dart/SDK trước khi có báo cáo khả thi, danh sách gói, nguồn tải, dung lượng, tác động và phê duyệt.
5. Gradle chạy độc lập không chứng minh Flutter Android toolchain chạy được.
6. Cần kiểm chứng Flutter SDK có binary ARM64 Android-host phù hợp; Android SDK command-line tools/build-tools/platform-tools có thể chạy trong Termux; NDK/CMake và plugin Flutter tương thích; Gradle/AGP/JDK tương thích; khả năng ký và cài APK.
7. Nếu build trực tiếp không khả thi hoặc quá rủi ro, phải trình phương án thay thế; không tự chuyển sang cloud.

## 3. Task môi trường HEM đề xuất (chưa thực thi)
- HEM-ENV-001: kiểm kê đường dẫn, quyền ghi và backup workspace HEM.
- HEM-ENV-002: xác minh Java 25 trong shell task và Gradle 9.6.0.
- HEM-ENV-003: kiểm tra Git, version, repo state.
- HEM-ENV-004: đánh giá Flutter SDK ARM64 cho Termux bằng tài liệu chính thức và kiểm tra khả năng thực thi, chưa cài.
- HEM-ENV-005: đánh giá Android SDK/build-tools/platform-tools/NDK cần thiết, không dùng SDK dự án khác.
- HEM-ENV-006: thử nghiệm build tối thiểu trong sandbox HEM riêng chỉ sau phê duyệt cài đặt.
- HEM-ENV-007: ghi kết quả build, APK metadata, install/smoke test nếu được duyệt.
- Cổng ENV: chỉ qua khi có bằng chứng thực tế hoặc có quyết định chọn build ở môi trường khác.

## 4. Chỉ dẫn lệnh cho OpenCode
- Xác minh `pwd -P` phải nằm dưới `$HOME/HEM`.
- Mọi đường dẫn được chuẩn hóa và kiểm tra prefix workspace trước khi ghi.
- Lưu lệnh, exit code, stdout/stderr và timestamp.
- Không dùng `sudo`, `pkg install`, `curl | sh`, `rm -rf`, `git reset --hard`, `git clean`, hoặc thao tác trên SDK khác.
- Không tự khởi chạy daemon/server nền nếu chưa được yêu cầu.
