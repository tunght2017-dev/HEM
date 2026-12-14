# 06 - ĐỐI CHIẾU KẾ HOẠCH 112 TASK (TASK CROSSWALK AUDIT)

- Trạng thái: PHÂN TÍCH
- Nguồn chính: `docs/EXECUTION/01_TASK_CATALOG_112_TASKS.md` (112 task), `docs/SOURCE_BASELINE/Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` (112 mã trích được), `docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` §I2 (~143 ID), `progress/status.json` (112).

## 1. SỰ KIỆN

### 1.1 Kiểm kê DOCX (trích XML)
- Tổng mã task nhận diện: **112**.
- Phân bố: ENV 10, PROJ 6, CORE 8, DB 8, AUTH 7, HR 8, ORG 4, EQ 5, INV 9, ASG 4, MNT 4, DOC 2, REP 5, BKP 5, AUD 1, UI 4, QA 7, REL 6, AI 9.
- Các mã (theo catalog): ENV-001..010; PROJ-001..006; CORE-001..008; DB-001..008; AUTH-001..007; HR-001..008; ORG-001..004; EQ-001..005; INV-001..009; ASG-001..004; MNT-001..004; DOC-001..002; REP-001..005; BKP-001..005; AUD-001; UI-001..004; QA-001..007; REL-001..006; AI-001..009.

### 1.2 Khớp catalog HEM
- `docs/EXECUTION/01_TASK_CATALOG_112_TASKS.md` liệt kê đúng 112 ID/tên khớp với các ID trích từ DOCX (đối chiếu tên nhóm và ID).
- `progress/status.json` chứa 112 task, tất cả `NOT_STARTED`, `approval_status=NOT_APPROVED`. Khớp số lượng.

### 1.3 Mâu thuẫn với MASTER_SPEC §I2
- §I2 có bộ ID khác/tên khác và tổng ~143. Ví dụ: ENV-002 MD="Kiểm tra Git" vs DOCX="Kiểm tra dung lượng ổ đĩa"; MD có STK-001..006 nhưng DOCX không có nhóm STK; DOCX có AUD/UI nhưng MD không có nhóm AUD/UI test tương ứng.
- P10_STK trong HEM phases = "Thu hồi và trả" (trùng ASG) trong khi MD §I2 gọi STK = "Kiểm kê" và DOCX không có nhóm STK.

## 2. PHÂN LOẠI 112 TASK

Nguyên tắc: phân loại dựa trên nội dung tên task + phụ thuộc đã biết + hồ sơ. "Đủ yêu cầu" ở đây chỉ là **mức có mô tả trong nguồn DOCX/catalog**; chi tiết phiếu task đầy đủ vẫn phải đọc DOCX trước khi chạy (theo CONTROL/00 mục 5).

### 2.1 Phân loại theo nhóm

| Nhóm | IDs | Phân loại chính | Ghi chú |
|---|---|---|---|
| ENV-001..010 | 10 | **Không phù hợp nguyên văn với MagicPad/Termux** (cần viết lại) | Tên task gốc gắn Windows/Git/VS Code/Flutter/Ollama/OpenCode-PC; một số mục tiêu vẫn cần nhưng cách làm khác. ENV-008/010 (Ollama/OpenCode) không phải yêu cầu app HEM. |
| PROJ-001..006 | 6 | Một phần khả thi; phụ thuộc D-010 | "Flutter skeleton/smoke test" phụ thuộc Flutter/Dart (D-010). PROJ-001/002/004/005 có thể làm sau khi quyết định stack. |
| CORE-001..008 | 8 | Phụ thuộc stack (D-010) + yêu cầu UI | Cần Flutter? Nếu stack đổi thì toàn bộ đổi. |
| DB-001..008 | 8 | Phụ thuộc D-001/D-002/D-003/D-008 | DB-001 "chốt schema" bị chặn bởi quyết định OPEN; DB-002 phụ thuộc stack. |
| AUTH-001..007 | 7 | Phụ thuộc D-008/D-009 + DB + stack | Thiết kế permission matrix có thể làm tài liệu; code bị chặn. |
| HR-001..008 | 8 | Phụ thuộc DB/Auth/stack + Q-06/Q-07 | |
| ORG-001..004 | 4 | Phụ thuộc DB/Auth/stack | |
| EQ-001..005 | 5 | Phụ thuộc D-003 + DB/Auth/stack | EQ-002 trùng nghĩa D-003. |
| INV-001..009 | 9 | Phụ thuộc D-002/D-003 + DB/Auth/stack | |
| ASG-001..004 | 4 | Phụ thuộc D-003/D-006 + INV/HR | |
| MNT-001..004 | 4 | Phụ thuộc EQ/Auth/stack | |
| DOC-001..002 | 2 | Phụ thuộc D-004 | |
| REP-001..005 | 5 | Phụ thuộc dữ liệu + D-006 + quyền | |
| BKP-001..005 | 5 | Phụ thuộc D-007 | |
| AUD-001 | 1 | Phụ thuộc Auth/DB | |
| UI-001..004 | 4 | Phụ thuộc có UI chạy được | |
| QA-001..007 | 7 | Phụ thuộc tính năng đã có | |
| REL-001..006 | 6 | Phụ thuộc D-010 + signing + Android toolchain | |
| AI-001..009 | 9 | Phụ thuộc quy trình/status; AI-004/005 có thể là tài liệu; AI-006/008 cần toolchain | Một phần là tự động hóa dev, không phải tính năng app. |

### 2.2 Đánh giá theo 8 tiêu chí (tổng hợp)

| Tiêu chí | Số task (ước lượng) | Task đại diện | Bằng chứng |
|---|---:|---|---|
| 1. Có yêu cầu đủ rõ (ở mức mục tiêu) | 112 | tất cả có ID+tên trong catalog | `01_TASK_CATALOG_112_TASKS.md` |
| 2. Thiếu điều kiện đầu vào | 112 | tất cả cần quyết định stack/môi trường hoặc phụ thuộc task trước | không có source, không Flutter, OPEN decisions |
| 3. Trùng lặp | 3-6 | EQ-002 trùng D-003; ASG-003/04 chồng phần P10_STK; PROJ-005 chồng hồ sơ đã có | đối chiếu catalog + phases |
| 4. Mâu thuẫn | 10+ | nhóm ENV/PROJ/REL giả định Windows/Flutter; DB-001..008 gắn schema chưa chốt | DOCX mục 0 + MD I2 vs SPEC 02 |
| 5. Phụ thuộc quyết định OPEN | ~90 | DB/EQ/INV/ASG/BKP/AUTH/DOC/REP/REL hầu hết | D-001..D-010 mapping |
| 6. Không phù hợp MagicPad/Termux nguyên văn | 10 | ENV-001..007,009,010 (Windows/VS Code/Ollama/PowerShell) | tên task + DOCX context |
| 7. Cần chia nhỏ | ~20 | QA-002, QA-005, QA-007, REL-005, INV-008, UI-001 | phạm vi rộng |
| 8. Chưa có tiêu chí nghiệm thu định lượng | 112 | tất cả mới có tiêu đề; phiếu chi tiết phải lấy từ DOCX và bổ sung | catalog chỉ có ID/tên; CONTROL/00 mục 5 |

> Lưu ý: các con số ở cột "ước lượng" là **NHẬN ĐỊNH** dựa trên đọc catalog + nguồn; không phải đo đếm tự động theo nội dung đầy đủ từng phiếu DOCX.

### 2.3 Task có thể làm ở pha tài liệu (không đụng code/môi trường) — đề xuất

Các task sau có thể được ánh xạ thành công việc tài liệu khi được duyệt: DB-001 (chốt schema tài liệu), AUTH-001 (permission matrix), EQ-002 (chốt mô hình theo D-003) — nhưng đều **bị chặn bởi quyết định OPEN**. Do đó hiện tại: **không có task triển khai nào sẵn sàng chạy an toàn**.

## 3. NHẬN ĐỊNH

- Catalog 112 task là chỉ mục trung thực của DOCX, nhưng **không dùng nguyên văn được** cho môi trường MagicPad/Termux và stack chưa chốt.
- Cần một "task remap" được chủ dự án duyệt: giữ ID nguồn để truy vết, thêm cột "Termux adaptation / Blocked by / Evidence".
- P10_STK phase cần đổi tên/align (stocktaking vs return) — hiện gây nhầm.

## 4. ĐỀ XUẤT

- Không chạy task code nào. Ưu tiên lập bảng đối chiếu chi tiết từng ID (đọc phiếu DOCX đầy đủ) sau khi chốt D-010/D-001..D-003.
- Đánh dấu ENV-001..010 là "cần viết lại cho Termux/MagicPad" (giữ ID gốc, thêm phiên bản điều chỉnh được duyệt).
