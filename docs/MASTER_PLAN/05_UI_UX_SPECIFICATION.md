# 05 - UI/UX SPECIFICATION
Trạng thái: DRAFT.

## 1. Nguyên tắc
Giao diện tiếng Việt, Material 3 dự kiến, ưu tiên offline.
Thiết kế responsive cho màn hình điện thoại và máy tính bảng.
Có trạng thái loading, empty, success và error; không báo thành công giả.

## 2. Danh sách màn hình
UI-01 Khởi tạo ứng dụng và kiểm tra dữ liệu.
UI-02 Đăng nhập.
UI-03 Trang tổng quan.
UI-04 Danh sách nhân viên.
UI-05 Chi tiết và chỉnh sửa nhân viên.
UI-06 Phòng ban.
UI-07 Chức vụ.
UI-08 Danh mục thiết bị.
UI-09 Danh sách thiết bị.
UI-10 Chi tiết thiết bị.
UI-11 Danh sách kho.
UI-12 Tồn kho và lịch sử nhập xuất.
UI-13 Phiếu nhập/xuất/điều chỉnh.
UI-14 Bàn giao thiết bị.
UI-15 Thu hồi và trả thiết bị.
UI-16 Bảo trì.
UI-17 Báo cáo.
UI-18 Tài khoản và phân quyền.
UI-19 Sao lưu và khôi phục.
UI-20 Nhật ký và cài đặt.

## 3. Quy tắc tương tác
Form phải kiểm tra dữ liệu trước khi lưu.
Màn hình danh sách hỗ trợ tìm kiếm, lọc, sắp xếp và phân trang phù hợp.
Thao tác nguy hiểm cần xác nhận và nêu rõ hậu quả.
Sau khi lưu phải đọc lại dữ liệu từ repository.
Không đặt logic nghiệp vụ trong widget.

## 4. Tablet
Tận dụng không gian bằng bố cục danh sách/chi tiết khi phù hợp.
Không kéo giãn biểu mẫu quá rộng; giới hạn chiều rộng nội dung.
Hỗ trợ xoay màn hình và vùng thao tác cảm ứng.

## 5. Tiêu chí nghiệm thu UI
Không tràn nội dung ở kích thước hỗ trợ; chữ tiếng Việt hiển thị đúng;
trạng thái rỗng/lỗi rõ ràng; điều hướng nhất quán; kiểm tra quyền.
