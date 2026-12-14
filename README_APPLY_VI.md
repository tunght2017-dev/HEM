# HEM – GÓI BỔ SUNG HỒ SƠ THIẾT KẾ VÀ TRIỂN KHAI KỸ THUẬT

**Mục đích:** bổ sung vào dự án `~/HEM` một lớp tài liệu điều khiển triển khai chi tiết, giữ nguyên 34 tài liệu hiện có và lưu hai tài liệu nguồn gốc làm căn cứ báo cáo tiến độ.

## Nội dung gói
- `docs/SOURCE_BASELINE/`: bản sao nguyên trạng hai tài liệu nguồn do người dùng chỉ định.
- `docs/CONTROL/`: thứ bậc tài liệu, đối chiếu mâu thuẫn, quyết định OPEN/CONFIRMED, quy tắc thay đổi.
- `docs/SPECIFICATIONS/`: đặc tả kỹ thuật, database, UI, nghiệp vụ, kiểm thử và điều chỉnh môi trường Termux.
- `docs/EXECUTION/`: danh mục 112 task nguồn, mẫu task card, cổng nghiệm thu, hợp đồng OpenCode.
- `progress/`: status JSON khởi tạo, dashboard, log task/test và mẫu báo cáo.
- `reports/`: để lưu báo cáo tiến độ thực tế theo từng mốc.

## Cách áp dụng
1. Giải nén thư mục `HEM_TECHNICAL_SUPPLEMENT` vào nơi tạm trên thiết bị.
2. Sao chép các thư mục `docs/SOURCE_BASELINE`, `docs/CONTROL`, `docs/SPECIFICATIONS`, `docs/EXECUTION`, `progress`, `reports` vào `~/HEM/`, giữ nguyên các thư mục và file hiện có.
3. Không ghi đè 34 tài liệu hiện tại. Nếu tên trùng, dừng và đối chiếu trước.
4. Mở OpenCode tại workspace `~/HEM`.
5. Giao OpenCode đọc `docs/CONTROL/00_DOCUMENT_AUTHORITY_AND_CROSSWALK.md` trước, sau đó đọc toàn bộ `docs/SOURCE_BASELINE/`, `docs/CONTROL/`, `docs/SPECIFICATIONS/`, `docs/EXECUTION/`.
6. OpenCode chỉ được làm task đầu tiên sau khi người dùng duyệt báo cáo đối chiếu và các quyết định ảnh hưởng task đó.

## Trạng thái
- Đây là **bản bổ sung kỹ thuật đề xuất**, không phải bằng chứng nghiệm thu.
- 34 tài liệu cũ vẫn là bản gốc tại thời điểm tạo gói.
- Mọi lựa chọn đang OPEN vẫn OPEN.
- Chưa có source code, package, Flutter SDK hoặc APK nào được tạo bởi gói này.
