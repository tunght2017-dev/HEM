# 11 - RELEASE PLAN
Trạng thái: DRAFT - chưa có bản phát hành.

## 1. Điều kiện trước phát hành
P00 được kiểm tra và phê duyệt; các quyết định cần thiết đã đóng;
các phase bắt buộc hoàn thành; test trọng yếu đạt; backup/restore được thử.
Không còn lỗi nghiêm trọng chưa xử lý.

## 2. Chuẩn bị
Xác định application ID, version, version code, signing strategy,
chính sách lưu trữ và quyền Android. Không đưa khóa ký vào repository.
Kiểm tra build sạch từ source đã được kiểm soát.

## 3. Kiểm thử phát hành
Cài APK trên thiết bị mục tiêu; thử khởi động, offline, cơ sở dữ liệu,
quyền, backup/restore, nâng cấp và dữ liệu lớn phù hợp.

## 4. Bàn giao
Lưu APK, checksum, phiên bản source, test report và hướng dẫn cài đặt.
Ghi rõ giới hạn đã biết và quy trình khôi phục.

## 5. Trạng thái hiện tại
Chưa có source HEM, chưa có APK HEM và chưa xác nhận toolchain.
Không tuyên bố sẵn sàng phát hành trước khi có bằng chứng.
