# 10 - ĐỀ XUẤT BƯỚC TIẾP THEO (RECOMMENDED NEXT STEPS)

- Trạng thái: ĐỀ XUẤT (không phải phê duyệt)
- Điều kiện tiên quyết: chủ dự án đọc báo cáo 01-09.

## 1. Trình tự đề xuất

### Bước 0 — Chốt quyết định (BẮT BUỘC trước code)
1. Chốt D-010 (stack/build strategy). Không bắt đầu P01/P02 nếu chưa chốt.
2. Chốt D-001 (single-device hay multi-device).
3. Chốt D-002, D-003 (kho, serial/số lượng) — chặn schema.
4. Chốt D-008, D-009 (phiên, mật khẩu/secure storage).
5. Chốt D-004, D-005, D-006, D-007 trước module tương ứng.

### Bước 1 — Chuẩn hóa baseline tài liệu (không code)
- Chốt nguồn task: DOCX 112 task.
- Chốt schema canonical: E4/SPEC03; cập nhật hoặc đánh dấu MASTER_PLAN/03.
- Làm rõ P10 (stocktake vs return) và ánh xạ STK.
- Tạo bảng ánh xạ task đầy đủ (đọc phiếu DOCX) với cột: blocked-by, stack-dependent, env-adapted.
- Xuất bản "Baseline Alignment" để chủ dự án duyệt.

### Bước 2 — Kiểm chứng môi trường (tương ứng D-010)
- Nếu chọn Flutter: thử nghiệm Flutter trên ARM64 trong sandbox riêng có backup; không dùng SDK dự án khác; ghi log đầy đủ. (Cần phê duyệt cài đặt.)
- Nếu chọn Kotlin/Gradle: xác minh AGP + Android SDK cmdline-tools khả dụng cho ARM64 hoặc dùng aapt2/build-tools local phù hợp; thử compile project mẫu trong sandbox. (Cần phê duyệt.)
- Nếu chọn CI build: thiết lập repo Git và CI x86_64.

### Bước 3 — Khởi tạo nền tảng (sau Bước 0-2)
- Khởi tạo Git (nếu duyệt).
- Tạo skeleton dự án theo stack đã chốt.
- Tạo schema DDL v1 + migration + integrity tests.
- Chỉ làm module có quyết định đã CONFIRMED.

### Bước 4 — Phát triển module theo cổng
- Thứ tự đề xuất sau nền tảng: AUTH -> ORG -> HR -> EQ -> INV -> ASG -> MNT -> REP -> BKP.
- Mỗi module: thiết kế -> code -> unit test -> integration test -> báo cáo bằng chứng -> chờ duyệt.

### Bước 5 — QA/Release
- Chạy regression, backup/restore, offline, performance cơ bản.
- Build APK, ký (nếu duyệt), cài thử, smoke test.

## 2. VIỆC CÓ THỂ LÀM NGAY (không chặn bởi code)

- Hoàn thiện ma trận quyền (draft) để chủ dự án phản hồi.
- Soạn danh sách enum trạng thái đề xuất.
- Soạn data dictionary từ E4.
- Đọc chi tiết 112 phiếu task từ DOCX và lập crosswalk đầy đủ.

Các việc trên vẫn cần **phê duyệt phạm vi** vì sẽ tạo thêm tài liệu trong `docs/`.

## 3. KHÔNG LÀM KHI CHƯA ĐƯỢC PHÉP

- Không cài Flutter/Dart/SDK/NDK/package.
- Không tạo mã nguồn ứng dụng HEM.
- Không tạo DB/migration.
- Không sửa tài liệu nguồn.
- Không dùng SDK `~/AI-DOCUMENT-ANDROID`.
- Không tự chuyển OPEN -> CONFIRMED.
