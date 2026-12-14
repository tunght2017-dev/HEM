# 09 - BÁO CÁO THIẾU SÓT VÀ MÂU THUẪN (GAP & CONFLICT REPORT)

- Trạng thái: PHÂN TÍCH
- Nguồn: đối chiếu các báo cáo 01-08 và tài liệu gốc.

## 1. MÂU THUẪN

| ID | Mâu thuẫn | Bằng chứng | Tác động | Hướng xử lý đề xuất |
|---|---|---|---|---|
| C-001 | Hai file MD nguồn trùng nội dung (SHA256 giống nhau) | 01,02; SHA256 `f710a399...` | "3 nguồn" thực chất 2 nội dung | Giữ 1 bản canonical, đánh dấu bản sao (cần phê duyệt) |
| C-002 | Bộ task MD §I2 (~143) khác DOCX 112 | 02,06 | Chọn sai bộ task để thực thi | Chốt DOCX 112 làm baseline; MD §I2 chỉ tham chiếu lịch sử |
| C-003 | ID task trùng tên khác nghĩa (ENV-002/003...) | 06 | Nhầm điều kiện đầu vào/tiêu chí | Không dùng MD task ID cho thực thi; dùng catalog 112 |
| C-004 | Schema DB mâu thuẫn: `MASTER_PLAN/03` vs `SPECIFICATIONS/03`/E4 | 04 | Migration/code sai | Chọn SPEC03/E4 làm canonical, cập nhật/đánh dấu 03 |
| C-005 | P10_STK = "Thu hồi và trả" nhưng STK trong MD = "Kiểm kê"; DOCX không có STK | 06 | Sai module/thiếu kiểm kê | Đổi tên/ánh xạ phase; bổ sung module kiểm kê vào plan khi duyệt |
| C-006 | DOCX mục 0 "Quyết định và giả định đã chốt" vs CONTROL/01 D-001..D-010 OPEN | 02,05 | Hiểu nhầm phê duyệt | Chỉ tuân theo Decision Log/CONFIRMED rõ ràng của chủ dự án |
| C-007 | Môi trường nguồn Windows/Flutter vs thực tế Termux ARM64 không Flutter | 02,07 | Task ENV/PROJ/REL không áp dụng nguyên văn | Dùng SPEC 02 làm lớp điều chỉnh; viết lại task env khi duyệt |
| C-008 | SPEC 02 nêu Java 21.0.11 lỗi, nhưng thực tế Java 25 đã là mặc định | 07 | Thông tin cũ gây nhiễu | Ghi nhận hiện trạng mới trong audit; không sửa nguồn |
| C-009 | `role_permissions` + `users.role_id` (E4) vs thêm `user_roles` (03) | 04 | RBAC model mơ hồ | Chốt 1 mô hình RBAC |
| C-010 | Thu hồi: returns/return_details (03) vs assignment_lines trạng thái trả (E4) | 04 | Dữ liệu thu hồi không nhất quán | Chốt pattern và cập nhật schema |

## 2. THIẾU SÓT

| ID | Thiếu sót | Ảnh hưởng | Cần làm gì |
|---|---|---|---|
| G-001 | Không có `SPECIFICATIONS/01_*` (đánh số từ 02) | Thiếu tài liệu? hoặc đánh số lệch | Chủ dự án xác nhận |
| G-002 | Không có DDL SQL / ERD / migration script | Không thể tạo DB | Soạn sau khi chốt D-001..D-003 |
| G-003 | Không có ma trận quyền hành động × vai trò × data scope | Auth không thể code đúng | Cần Q-05 + tài liệu AUTH-001 |
| G-004 | Không có danh sách enum trạng thái chính thức | Data validation/DB check thiếu | Chốt cho employee/equipment/assignment/maintenance/document |
| G-005 | Không có wireframe/mockup chi tiết | UI rủi ro lệch kỳ vọng | SPEC 04 là khung; cần mockup khi vào UI |
| G-006 | Không có mẫu biên bản/báo cáo thật | Xuất PDF/print không chốt | Cần D-006 + mẫu |
| G-007 | Không có `.git` trong HEM | Không checkpoint/rollback | Xin phép init git |
| G-008 | Không có source code, test, build script, CI | Không có sản phẩm chạy | Phụ thuộc D-010 + các quyết định |
| G-009 | Không có quy trình import Excel mẫu | D-005 không triển khai được | Cần quyết định + template |
| G-010 | Không có chính sách backup (vị trí, số bản, mã hóa) | BKP không chốt | Cần D-007 |
| G-011 | Không có data dictionary dạng bảng đầy đủ | Dev phải suy đoán kiểu/ràng buộc | Xuất từ schema canonical |
| G-012 | Không có kịch bản test dữ liệu lớn/edge concurrency | QA thiếu | Bổ sung trong QA plan |
| G-013 | Chưa có ánh xạ task DOCX đầy đủ (chỉ có ID/tên) | Thực thi task thiếu bước chi tiết | Đọc phiếu DOCX đầy đủ khi lập task |

## 3. ĐIỂM CẦN LÀM RÕ NGAY

1. Chọn stack triển khai (D-010). 
2. Chọn nguồn task chuẩn (đề xuất DOCX 112). 
3. Chọn schema canonical (đề xuất E4/SPEC03). 
4. Làm rõ "kiểm kê" vs "thu hồi" trong phase P10. 
5. Xác nhận có dùng Git cho HEM không. 
6. Xác nhận có được phép tạo project skeleton sau khi chốt D-010 không.

## 4. ĐỀ XUẤT

- Lập biên bản "Baseline Alignment" (1 tài liệu) để chốt: nguồn task, schema canonical, stack, quy ước phase. Chỉ sau khi chủ dự án duyệt.
