# 04 - SECURITY AND PERMISSIONS
Trạng thái: DRAFT.

## 1. Vai trò
Administrator: quản trị tài khoản, cấu hình và toàn bộ nghiệp vụ.
Manager: xem báo cáo và phê duyệt nghiệp vụ theo phân quyền.
Warehouse: quản lý kho, nhập xuất, bàn giao và thu hồi được cấp quyền.
Viewer: chỉ xem dữ liệu được phép.

## 2. Nguyên tắc phân quyền
Mặc định từ chối nếu chưa cấp quyền. Kiểm tra quyền tại tầng nghiệp vụ.
Ẩn nút giao diện không thay thế kiểm tra quyền. Ghi audit cho thao tác
nhạy cảm: đăng nhập, thay đổi quyền, điều chỉnh kho, bàn giao, trả,
khôi phục và thay đổi cấu hình.

## 3. Tài khoản
Username duy nhất. Không có mật khẩu mặc định cố định.
Không lưu mật khẩu dạng văn bản thuần. Chọn thuật toán băm mật khẩu
chỉ sau khi xác minh thư viện tương thích Android offline.
Không ghi mật khẩu, token hoặc dữ liệu xác thực vào log.

## 4. Dữ liệu cá nhân
Chỉ thu thập dữ liệu cần cho nghiệp vụ. Hạn chế hiển thị và xuất dữ liệu
theo vai trò. Không tự động tải dữ liệu nhân sự lên cloud hoặc dịch vụ AI.

## 5. Phiên và khóa
Cần đánh giá secure storage trên Android trước khi chốt cách lưu khóa.
Có chính sách khóa ứng dụng, đăng xuất và xử lý thiết bị dùng chung.
Chi tiết thời hạn phiên vẫn OPEN.

## 6. Kiểm soát sao lưu
Bản sao lưu có manifest, phiên bản schema và checksum.
Khôi phục phải xác thực file, kiểm tra tương thích và có phương án quay lui.
