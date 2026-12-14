# 08 - SỔ RỦI RO (RISK REGISTER)

- Trạng thái: PHÂN TÍCH
- Phạm vi: dự án HEM trong `~/HEM`

## 1. Rủi ro

| ID | Rủi ro | Mức | Nguyên nhân | Tác động | Bằng chứng | Biện pháp kiểm soát | Trạng thái |
|---|---|---|---|---|---|---|---|
| R-001 | Không build APK Flutter trực tiếp trên Termux ARM64 | Rất cao | Android SDK/cmake/ninja x86_64; thiếu Flutter/Dart | Chặn REL/P15, có thể chặn toàn bộ stack Flutter | báo cáo 07; issue Flutter #189724 | Chốt D-010; chọn phương án B/C/D; không tự cài | OPEN |
| R-002 | Xung đột schema DB (2 mô hình) | Cao | `MASTER_PLAN/03` khác E4/SPEC03 | Migration sai, code sai, mất dữ liệu test | báo cáo 04 | Chọn 1 schema canonical trước DB-001 | OPEN |
| R-003 | Xung đột kế hoạch task (MD 143 vs DOCX 112) | Cao | Hai nguồn kế hoạch khác phiên bản | Thực thi sai task/thứ tự | báo cáo 02,06 | Chốt baseline DOCX 112, ánh xạ MD | OPEN |
| R-004 | Quyết định nghiệp vụ OPEN (D-001..D-009) | Cao | Chưa có xác nhận chủ dự án | Schema/UI/flow sai, phải làm lại | 09_DECISION_LOG, CONTROL/01 | Chốt theo thứ tự ưu tiên | OPEN |
| R-005 | Không có Git repo trong HEM | Trung bình | Chưa khởi tạo | Không có checkpoint/rollback theo quy trình | `ls -a` không có `.git` | Xin phép khởi tạo git + commit baseline tài liệu | NEED_USER_CONFIRMATION |
| R-006 | Thiếu Flutter/Dart/Android SDK cho HEM | Rất cao | Môi trường chưa cài | Không thể dev/build/test Flutter | kiểm tra command -v | Phụ thuộc D-010 | OPEN |
| R-007 | Rò rỉ dữ liệu nhạy cảm qua log/AI | Cao | Audit log before_json, AI local/cloud | Vi phạm bảo mật dữ liệu nhân sự | C13/E6/F2 | Masking, cấm cloud, không đưa dữ liệu thật vào prompt | OPEN |
| R-008 | Mất dữ liệu khi backup/restore sai | Cao | Chưa có cơ chế kiểm chứng | Mất DB/đính kèm | AC04, C14 NOT_IMPLEMENTED | Thiết kế atomic backup/restore + test trên dữ liệu giả | NOT_IMPLEMENTED |
| R-009 | Tồn kho âm / lệch sổ do transaction sai | Cao | Nghiệp vụ kho nhạy cảm | Sai số liệu nghiệp vụ | G1, FLOW-005/006 | Transaction, CHECK/service invariant, test concurrency | NOT_IMPLEMENTED |
| R-010 | Thu hồi vượt số bàn giao | Cao | Lỗi logic/thiếu constraint | Sai hồ sơ tài sản | C7, FLOW-004 | Validate outstanding quantity trong transaction | NOT_IMPLEMENTED |
| R-011 | Môi trường doc sai lệch với thực tế | Trung bình | SPEC 02 ghi Java 21 lỗi nhưng hiện tại Java 25 là mặc định | Người thực thi hiểu sai | báo cáo 07 mục 1 | Cập nhật báo cáo hiện trạng (tài liệu bổ sung, không ghi đè nguồn) | OPEN |
| R-012 | "Giả định đã chốt" trong DOCX bị hiểu nhầm là quyết định | Trung bình | DOCX mục 0 có cụm "chốt" | Tự ý khóa schema/flow | DOCX trích đoạn đầu | Tuân thủ CONTROL/00/01: chỉ CONFIRMED khi người dùng xác nhận | OPEN |
| R-013 | Thiếu SPECIFICATIONS/01 | Thấp | Đánh số bắt đầu từ 02 | Thiếu tài liệu tham chiếu | kiểm kê | Xác nhận có chủ đích hay thiếu | NEED_USER_CONFIRMATION |
| R-014 | Dùng nhầm SDK của AI-DOCUMENT-ANDROID | Cao | SDK tồn tại ở `~/AI-DOCUMENT-ANDROID/sdk` | Ảnh hưởng dự án khác / cấu hình sai | env + rule | Cấm trỏ ANDROID_HOME/SDK_ROOT tới đó | OPEN (ràng buộc) |
| R-015 | P10_STK bị hiểu nhầm (return vs stocktake) | Trung bình | Phase P10 đặt tên "Thu hồi và trả" | Làm sai module kiểm kê | P10_STK.md, MD §I2 | Chuẩn hóa tên/ID mapping khi được duyệt | OPEN |
| R-016 | Không có mã nguồn/không có test | Cao (tiến độ) | Dự án mới chỉ có docs | Không thể nghiệm thu chức năng | 0 source, TEST_REPORTS trống | Bắt đầu từ quyết định + thiết kế + skeleton sau khi duyệt | NOT_IMPLEMENTED |
| R-017 | Quyền truy cập dữ liệu nhạy cảm chưa chốt | Cao | Q-05/Q-06 OPEN | Lộ dữ liệu nhân sự | D-008/D-009/Q-05 | Ma trận quyền + test phân quyền | OPEN |

## 2. NHẬN ĐỊNH

- 5 rủi ro cao nhất hiện tại: R-001 (D-010/toolchain), R-002 (schema conflict), R-003 (task conflict), R-004 (OPEN decisions), R-016 (chưa có code nhưng tài liệu chưa sẵn sàng).
- Không có rủi ro nào đã được đóng bằng bằng chứng kiểm thử.

## 3. ĐỀ XUẤT

- Xử lý theo thứ tự: chốt D-010 -> chuẩn hóa schema/task -> khởi tạo Git (nếu duyệt) -> xác minh môi trường thực -> mới code.
