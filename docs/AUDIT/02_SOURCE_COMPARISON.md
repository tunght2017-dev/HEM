# 02 - ĐỐI CHIẾU TÀI LIỆU NGUỒN VÀ HỒ SƠ HEM (SOURCE COMPARISON)

- Trạng thái: OBSERVED (đối chiếu thực tế)
- Phạm vi: chỉ đọc trong `~/HEM`

## 1. SỰ KIỆN

### 1.1 Ba tài liệu nguồn được chỉ định

| Tệp | Kích thước | SHA256 | Đọc được | Ghi chú |
|---|---:|---|---|---|
| `docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` | 65331 | `f710a399...50fd9` | Có (markdown, 1485 dòng) | Hồ sơ tổng thể/SRS/kế hoạch |
| `docs/SOURCE_BASELINE/HEM_Bo_ho_so_thiet_ke_va_trien_khai_ky_thuat.md` | 65331 | `f710a399...50fd9` | Có (markdown, 1485 dòng) | **Trùng byte-for-byte với tệp trên** |
| `docs/SOURCE_BASELINE/Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` | 68399 | `5e022e4a...0aa6` | Có (trích XML qua unzip+xml.etree) | 1727 đoạn, 3 bảng, 112 task ID |
| `docs/SOURCE_BASELINE/SHA256SUMS.txt` | 344 | `da1789e1...` | Có | Khớp 3 tệp trên |

**Sự kiện xác minh:** `MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` và `HEM_Bo_ho_so_thiet_ke_va_trien_khai_ky_thuat.md` có cùng SHA256 và cùng kích thước => cùng nội dung. Do đó "3 tài liệu nguồn" thực chất cung cấp **2 nội dung nguồn khác nhau** (1 bản MD + 1 bản DOCX).

### 1.2 Nội dung nguồn MD (MASTER_SPEC...)
- Cấu trúc: Phần A (chỉ thị) đến Phần O (ghi chú mức độ hoàn thiện), kèm phụ lục A-M.
- Có SRS (B1-B5), đặc tả chức năng (C1-C14), UI (D), kỹ thuật/DB logic E4 (E1-E7), AI local (F), quy tắc nghiệp vụ (G), kiểm thử/tiêu chí (H), kế hoạch giai đoạn I (ENV/PROJ/CORE/DB/AUTH/ORG/HR/EQ/INV/ASG/STK/MNT/DOC/REP/BKP/QA/REL/AI) với danh sách task ID.
- Có mẫu phiếu task (J), quản lý tiến độ (K), danh sách quyết định OPEN (L: 20 câu), điều kiện bàn giao (M), lệnh khởi động (N).
- Bối cảnh môi trường trong nguồn: **Lenovo/Windows/PowerShell/VS Code/Flutter/Android** (mục 0 DOCX, A2/I1 của MD).

### 1.3 Nội dung nguồn DOCX (trích được)
- Tiêu đề: "KẾ HOẠCH TRIỂN KHAI CHI TIẾT ỨNG DỤNG QUẢN LÝ NHÂN SỰ VÀ THIẾT BỊ" (phiên bản 1.1, 12/12/2026). Môi trường nêu trong DOCX: Lenovo/Windows/VS Code/Flutter/Android.
- Chứa 112 mã task dạng `XXX-NNN – Tên` (đếm bằng regex trên đoạn trích): tổng 112.
- Phân bố: ENV 10, PROJ 6, CORE 8, DB 8, AUTH 7, HR 8, ORG 4, EQ 5, INV 9, ASG 4, MNT 4, DOC 2, REP 5, BKP 5, AUD 1, UI 4, QA 7, REL 6, AI 9.
- Có nhóm AUD, UI (kiểm thử UI) — nhóm này **không có** như phase/task group tương ứng trong MD §I2.

### 1.4 Đối chiếu với hồ sơ HEM hiện có

| Hạng mục | Nguồn MD | Nguồn DOCX | Hồ sơ HEM hiện có | Đối chiếu |
|---|---|---|---|---|
| Mục tiêu/phạm vi | Có (B, C) | Có (phần mô tả chung) | `MASTER_PLAN/00,01` tóm lược | Phù hợp ở mức cao; HEM rút gọn |
| Kiến trúc | E1-E3 (layered, feature-first) | Có đề cập | `MASTER_PLAN/02`, `SPECIFICATIONS/06` | Phù hợp; 06 chép lại nội dung nguồn |
| DB logic | E4 (bảng + trường) | Có DB tasks | `MASTER_PLAN/03`, `SPECIFICATIONS/03` | **MÂU THUẪN** (xem 1.5, báo cáo 04) |
| Quyết định OPEN | Phần L (20 câu), nhãn OPEN | Có giả định/chốt triển khai | `MASTER_PLAN/09` (D-001..D-010 OPEN), `CONTROL/01` (D-001..D-010 + Q-01..Q-20 OPEN) | HEM giữ OPEN đúng; nhưng DOCX có "giả định đã chốt" (mục 0) dễ gây hiểu nhầm |
| Task plan | §I2 (nhiều nhóm, ~143 ID) | 112 task có phiếu | `EXECUTION/01_TASK_CATALOG_112_TASKS.md` (112) + `progress/status.json` (112) | HEM chọn catalog 112 theo DOCX; nhưng MD §I2 vẫn là nguồn mâu thuẫn |
| Môi trường | Windows/Lenovo | Windows/Lenovo | `SPECIFICATIONS/02` điều chỉnh sang Termux/MagicPad; P00 ghi MagicPad/Termux | Có bổ sung điều chỉnh (đúng hướng) nhưng chưa kiểm chứng |
| Trạng thái thực thi | N/A | N/A | `progress/*`: NOT_STARTED/0 PASSED/0 APPROVED | Nhất quán, không có khẳng định sai |

### 1.5 Mâu thuẫn/khác biệt trọng yếu (đã xác minh)

1. **Trùng nguồn MD (F1):** hai file MD nguồn giống hệt nhau (SHA256 bằng nhau). Không phải 2 nội dung độc lập.
2. **Khác bộ task giữa MD và DOCX (F2/F3):**
   - MD §I2: ENV-002="Kiểm tra Git", ENV-003="Kiểm tra VS Code" ... (chuỗi khác). DOCX/catalog: ENV-002="Kiểm tra dung lượng ổ đĩa", ENV-003="Kiểm tra Git".
   - MD có PROJ-007, CORE-001..007 theo bộ khác; DOCX có PROJ-006 là cuối PROJ, CORE-001..008.
   - MD có STK-001..006, ASG-001..008, DB-001..008 theo tên khác; DOCX có STK không tồn tại như nhóm, ASG 4 task, DB-001..008 tên khác.
   - MD tổng ~143 task; DOCX 112 task. `status.json` theo 112 task DOCX.
3. **DOCX có nhóm AUD, UI (test UI) không có trong MD §I2; MD có STK không có trong DOCX** (F4).
4. **Giả định môi trường mâu thuẫn:** DOCX/MD nguồn gốc giả định Windows/PowerShell/Flutter; thực tế là HONOR MagicPad 3 / Android 17 / Termux ARM64 / không có Flutter. SPEC 02 có điều chỉnh nhưng còn OPEN (D-010).
5. **DOCX mục 0 nêu "Quyết định và giả định đã chốt..."** (trích đoạn đầu) — có thể bị đọc nhầm là đã phê duyệt; trong khi CONTROL/01 và MASTER_PLAN/09 giữ D-001..D-010 là OPEN. (Cần làm rõ thẩm quyền.)

## 2. NHẬN ĐỊNH

- Nguồn MD và DOCX không phải cùng một phiên bản kế hoạch task; HEM đã chọn DOCX làm catalog 112 task (đúng với CONTROL/00 mục 1) nhưng chưa gỡ bỏ/đánh dấu xung đột với MD §I2.
- Việc hai file MD trùng nhau làm giảm giá trị "đối chiếu 2 nguồn MD"; thực chất chỉ có 1 nguồn MD.
- Hồ sơ SPECIFICATIONS (03/05/06/07) sao chép nội dung nguồn MD => tạo nhiều bản sao cùng "nguồn sự thật", tăng rủi ro lệch phiên bản.

## 3. ĐỀ XUẤT

- Chủ dự án xác nhận **nguồn task nào là chuẩn** (DOCX 112 task hay MD §I2). Đề xuất: giữ DOCX 112 task làm baseline thực thi (đã được catalog hóa) và đánh dấu MD §I2 là tham chiếu lịch sử/cần ánh xạ.
- Tạo một bảng ánh xạ chính thức MD-task ↔ DOCX-task (hoặc tuyên bố MD task IDs không dùng cho thực thi).
- Xử lý trùng lặp 2 file MD nguồn: giữ 1 bản canonical, bản còn lại ghi chú là bản sao (chỉ khi được phép).

## 4. ĐIỂM CHƯA CHỨNG MINH

- Nội dung đầy đủ từng phiếu task trong DOCX (mục tiêu/điều kiện/bước/test) chưa được trích toàn văn vào báo cáo này; mới trích ID và số liệu. Cần đọc từng phiếu khi lập task card.
