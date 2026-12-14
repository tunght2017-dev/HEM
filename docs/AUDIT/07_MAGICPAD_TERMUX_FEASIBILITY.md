# 07 - ĐÁNH GIÁ KHẢ THI MÔI TRƯỜNG MAGICPAD 3 / TERMUX (FEASIBILITY)

- Trạng thái: PHÂN TÍCH (dựa trên quan sát thực tế + hồ sơ + tài liệu chính thức bên ngoài)
- Phạm vi: không cài đặt, không thay đổi cấu hình, không chạy lệnh nâng cấp.

## 1. SỰ KIỆN - Môi trường quan sát thực tế

| Hạng mục | Giá trị quan sát | Bằng chứng |
|---|---|---|
| Thiết bị | HONOR CGA-W00 (MagicPad 3) | `getprop ro.product.model/device` |
| Android | 17 (API 37) | `getprop ro.build.version.release/sdk` |
| ABI | arm64-v8a | `getprop ro.product.cpu.abi` |
| Termux | có (PREFIX=/data/data/com.termux/files/usr) | shell env |
| Dung lượng trống | ~95G (trên /data) | `df -h $HOME` |
| Java | OpenJDK 25.0.3 (javac có) | `java -version`, `javac` |
| JAVA_HOME | /data/data/com.termux/files/usr/lib/jvm/java-25-openjdk | env |
| Gradle | 9.6.0 | `gradle -v` |
| Python | 3.13.13 | `python3 -V` |
| aapt2 | có tại $PREFIX/bin/aapt2 | `command -v aapt2` |
| Flutter | MISSING | `command -v flutter` |
| Dart | MISSING | `command -v dart` |
| adb | MISSING | `command -v adb` |
| sdkmanager | MISSING | `command -v sdkmanager` |
| ANDROID_HOME | chưa đặt | env |
| ANDROID_SDK_ROOT | chưa đặt | env |
| Git | có (/usr/bin/git) | `command -v git` |
| Repo HEM | không có `.git` | kiểm tra thư mục |
| SDK dự án khác | `~/AI-DOCUMENT-ANDROID/sdk` tồn tại (không được dùng cho HEM) | kiểm kê home |

**SỰ KIỆN đối chiếu hồ sơ:** SPEC 02 ghi "Java 21.0.11 gây ProtoLogNative..." nhưng thực tế hiện tại Java 25.0.3 đã là mặc định/JAVA_HOME. Đây là lệch giữa hồ sơ và hiện trạng.

## 2. SỰ KIỆN - Tham chiếu kỹ thuật chính thức (bên ngoài)

Các nguồn sau được tra cứu để đánh giá D-010 (không cài đặt, không tải gói):

1. Flutter docs "Supported deployment platforms" (https://docs.flutter.dev/reference/supported-platforms) — liệt kê platform/target hỗ trợ triển khai (Android/iOS/desktop/web); không phải bằng chứng host build Flutter trên Linux ARM64.
2. Flutter issue #189724 "Flutter cannot build Android APK on native Linux ARM64 host because ARM64 Android gen_snapshot artifacts are missing" (mở 2026-07-08, cập nhật 2026-07-21): người báo cáo thử trên native Linux ARM64 (aarch64), Flutter 3.38.5 / 3.44.7 stable, gặp lỗi do CMake/Ninja trong Android SDK là binary x86_64 (`file .../cmake` => ELF x86-64) và không chạy trên host aarch64. Bằng chứng từ issue cho thấy **build APK Flutter trực tiếp trên host Linux ARM64 không được xác nhận hoạt động** với toolchain Android SDK chuẩn.
3. Android Developers "SDK Platform Tools release notes" (https://developer.android.com/tools/releases/platform-tools) chỉ cung cấp tải về Linux (không ghi linux-arm64). Android SDK cmdline-tools/SDK components chính thức không cung cấp bản linux/arm64 đầy đủ (issue tracker Google 227219818 được cộng đồng trích dẫn; cũng phù hợp với thực tế cmake x86_64 trong issue #189724).

> NHẬN ĐỊNH: các nguồn trên là dấu hiệu mạnh rằng toolchain Flutter+Android SDK chuẩn **không sẵn sàng cho host Linux ARM64**. Đây KHÔNG phải chứng nhận "bất khả thi tuyệt đối" trong mọi cấu hình, nhưng là rủi ro cao có bằng chứng.

## 3. ĐÁNH GIÁ RỦI RO THEO HẠNG MỤC

| Hạng mục | Đánh giá | Mức rủi ro | Căn cứ |
|---|---|---|---|
| Cài Flutter/Dart trên Termux ARM64 | Chưa xác minh; không có bằng chứng hỗ trợ chính thức cho host ARM64 Termux | CAO | Flutter docs không nêu Termux ARM64; không có binary trong máy |
| Biên dịch Android bằng Flutter trên ARM64 | Rủi ro rất cao / chưa khả thi với SDK chuẩn | RẤT CAO | Issue #189724, CMake/Ninja x86_64 |
| Android SDK cmdline-tools | Không có bản linux-arm64 chính thức | RẤT CAO | Android docs/download thực tế; issue 227219818 |
| Gradle/JDK | Gradle 9.6.0 + JDK 25.0.3 chạy được (đã quan sát) | THẤP cho Java/Gradle đơn lẻ | lệnh `gradle -v`, `java -version` |
| NDK/CMake | Rủi ro cao (thường x86_64) | CAO | issue #189724 |
| SQLite | Khả thi (SQLite là thư viện nhúng; trên Android/Termux đều dùng được) | THẤP | đặc tính SQLite |
| Kiểm thử | Unit test Dart/Flutter không chạy khi chưa có Flutter; test Java/Gradle có thể chạy | CAO (theo stack Flutter) | thiếu Flutter/Dart |
| Ký APK | Có thể làm nếu có JDK/keytool và APK đã build; phụ thuộc build | TRUNG BÌNH | JDK có, nhưng chưa có APK |
| Đóng gói/xuất APK | Bị chặn bởi build toolchain | RẤT CAO | D-010 |
| Bộ nhớ/dung lượng | 95G trống là đủ; RAM chưa đo trực tiếp | THẤP-TRUNG BÌNH | df -h |

## 4. PHƯƠNG ÁN CHO D-010 (trình chủ dự án quyết định)

### Phương án A — Flutter trên Termux ARM64 (native)
- Mô tả: cài Flutter/Dart ARM64 + tự dựng SDK toolchain tương thích.
- Ưu: đúng stack hồ sơ.
- Nhược: chưa có bằng chứng chính thức; rủi ro lớn với Android SDK/CMake/NDK x86_64; có thể tốn nhiều công thử sai.
- Tác động: D-010 quyết định trực tiếp; có thể chặn toàn bộ P01-P15.
- Trạng thái: NOT_VERIFIED.

### Phương án B — Flutter dev trên máy, build APK trên CI x86_64 (GitHub Actions/PC khác)
- Mô tả: giữ Flutter; build/test nặng chạy trên x86_64.
- Ưu: tương thích hệ sinh thái Flutter; tránh hạn chế ARM64 host.
- Nhược: phụ thuộc máy/CI khác; cần mạng/CI (phải được duyệt); không "build trực tiếp trên MagicPad".
- Tác động: thay quy trình REL/ENV; cần repo Git, CI config.
- Trạng thái: NEED_USER_CONFIRMATION.

### Phương án C — Đổi stack sang Android native Kotlin + Gradle (Termux/ARM64-friendly)
- Mô tả: dùng JDK 25 + Gradle 9.6 đã có; build bằng Gradle/AGP; UI XML/Compose tùy chọn.
- Ưu: tận dụng công cụ đã có; không cần Flutter/Dart; phù hợp ARM64 nếu dùng toolchain phù hợp.
- Nhược: **mâu thuẫn với kiến trúc Flutter đã ghi trong hồ sơ**; cần viết lại SPEC/MASTER_PLAN/Tasks; chi phí chuyển đổi lớn.
- Tác động: thay đổi toàn bộ P02-P16, DB layer, UI, test framework.
- Trạng thái: NEED_USER_CONFIRMATION (quyết định kiến trúc lớn).

### Phương án D — Hybrid (thiết kế/DB/tài liệu trước, build ngoài máy)
- Mô tả: hoàn tất thiết kế + test logic thuần trong Termux; đóng gói APK ở môi trường x86_64.
- Ưu: tiến độ tài liệu/logic không bị chặn hoàn toàn.
- Nhược: vẫn chưa xác minh build trên thiết bị mục tiêu.

## 5. KẾT LUẬN

- **D-010:** OPEN / NOT_VERIFIED. Bằng chứng hiện tại nghiêng về "rủi ro rất cao" cho build Flutter APK trực tiếp trên Termux ARM64.
- **Không được kết luận "đã build được APK trên MagicPad"**. Chưa có APK HEM, chưa có mã nguồn HEM.
- Các kiểm tra có thể làm an toàn tiếp (khi được duyệt): kiểm kê phiên bản tool, xác minh Gradle tasks, thử tạo project Gradle Java nhỏ trong sandbox (không phải app HEM) — nhưng cần xin phép vì tạo file ngoài `docs/AUDIT/`.

## 6. ĐỀ XUẤT

- Chủ dự án chốt D-010 trước mọi task code.
- Nếu chọn B hoặc C: cập nhật CONTROL/Decision Log, MASTER_PLAN/02, toàn bộ task ENV/PROJ/REL/CORE.
- Không dùng `~/AI-DOCUMENT-ANDROID/sdk` cho HEM.
