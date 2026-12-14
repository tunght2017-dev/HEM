# 01 - KIỂM KÊ TỆP VÀ KHẢ NĂNG ĐỌC (FILE INVENTORY)

- Trạng thái báo cáo: OBSERVED (dựa trên lệnh kiểm kê thực tế)
- Ngày kiểm kê: 2026-12-14 (phiên làm việc hiện tại)
- Phạm vi: chỉ `~/HEM` (=/data/data/com.termux/files/home/HEM)
- Ghi chú: Không sửa/xóa/đổi tên bất kỳ tệp nào. Không truy cập dự án khác.

## 1. SỰ KIỆN - Bằng chứng kiểm kê

### 1.1 Lệnh/quan sát
- `ls ~/HEM` cho thấy: `README_APPLY_VI.md`, `docs/`, `progress/`, `reports/`.
- `find . -type f | wc -l` = **60 tệp**.
- `du -sb .` = **382030 bytes** (toàn workspace HEM).
- Không có thư mục `.git` (`test -d .git` => không tồn tại).
- `docs/AUDIT/`, `docs/TEST_REPORTS/`, `docs/RELEASE/` đều **rỗng** tại thời điểm kiểm kê.

### 1.2 Kiểm kê theo nhóm

| Nhóm | Số tệp | Dung lượng (bytes, du -sb) | Khả năng đọc | Ghi chú |
|---|---:|---:|---|---|
| `docs/MASTER_PLAN/` | 12 | 38261 | Đọc được (text/markdown) | 00-11 |
| `docs/PHASES/` | 17 | 23363 | Đọc được | P00-P16 |
| `docs/ACCEPTANCE/` | 5 | 3009 | Đọc được | AC01-AC05 |
| `docs/SOURCE_BASELINE/` | 4 | 199405 | Đọc được (xem 1.3) | 2 md + 1 docx + SHA256SUMS.txt |
| `docs/SPECIFICATIONS/` | 6 | 59543 | Đọc được | 02-07 (thiếu số 01) |
| `docs/CONTROL/` | 2 | 9916 | Đọc được | 00, 01 |
| `docs/EXECUTION/` | 4 | 15540 | Đọc được | 01-04 |
| `docs/AUDIT/` | 0 | 0 | N/A (trống) | đích tạo báo cáo |
| `docs/TEST_REPORTS/` | 0 | 0 | N/A (trống) | chưa có bằng chứng test |
| `docs/RELEASE/` | 0 | 0 | N/A (trống) | chưa có bằng chứng release |
| `progress/` | 8 | 29845 | Đọc được | status.json + 7 md |
| `reports/` | 1 | 1020 | Đọc được | chỉ template |
| `README_APPLY_VI.md` (root) | 1 | 2128 | Đọc được | hướng dẫn áp gói |
| **Tổng** | **60** | **382030** | | |

### 1.3 Kiểm kê chi tiết từng tệp (đường dẫn, kích thước bytes, ngày mtime)

| Kích thước | Mtime | Đường dẫn |
|---:|---|---|
| 2128 | 2026-12-14 11:31 | `./README_APPLY_VI.md` |
| 694 | 2026-12-14 10:59 | `./docs/ACCEPTANCE/AC01_ENVIRONMENT.md` |
| 541 | 2026-12-14 10:59 | `./docs/ACCEPTANCE/AC02_DATABASE.md` |
| 585 | 2026-12-14 10:59 | `./docs/ACCEPTANCE/AC03_BUSINESS_FLOWS.md` |
| 565 | 2026-12-14 10:59 | `./docs/ACCEPTANCE/AC04_SECURITY_BACKUP.md` |
| 624 | 2026-12-14 10:59 | `./docs/ACCEPTANCE/AC05_RELEASE.md` |
| 5670 | 2026-12-14 11:31 | `./docs/CONTROL/00_DOCUMENT_AUTHORITY_AND_CROSSWALK.md` |
| 4246 | 2026-12-14 11:31 | `./docs/CONTROL/01_DECISION_REGISTER_AND_SOURCE_QUESTIONS.md` |
| 9638 | 2026-12-14 11:31 | `./docs/EXECUTION/01_TASK_CATALOG_112_TASKS.md` |
| 1755 | 2026-12-14 11:31 | `./docs/EXECUTION/02_TASK_CARD_TEMPLATE.md` |
| 2135 | 2026-12-14 11:31 | `./docs/EXECUTION/03_OPENCODE_EXECUTION_CONTRACT.md` |
| 2012 | 2026-12-14 11:31 | `./docs/EXECUTION/04_TRACEABILITY_MATRIX.md` |
| 5386 | 2026-12-14 10:40 | `./docs/MASTER_PLAN/00_MASTER_PLAN.md` |
| 10367 | 2026-12-14 10:41 | `./docs/MASTER_PLAN/01_PRODUCT_SPECIFICATION.md` |
| 8340 | 2026-12-14 10:55 | `./docs/MASTER_PLAN/02_SYSTEM_ARCHITECTURE.md` |
| 3334 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/03_DATABASE_DESIGN.md` |
| 1696 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/04_SECURITY_AND_PERMISSIONS.md` |
| 1783 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/05_UI_UX_SPECIFICATION.md` |
| 1271 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/06_BACKUP_AND_RECOVERY.md` |
| 1229 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/07_TEST_STRATEGY.md` |
| 1307 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/08_OPENCODE_EXECUTION_CONTRACT.md` |
| 1262 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/09_DECISION_LOG.md` |
| 1152 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/10_REQUIREMENTS_TRACEABILITY.md` |
| 1134 | 2026-12-14 10:59 | `./docs/MASTER_PLAN/11_RELEASE_PLAN.md` |
| 1469 | 2026-12-14 10:59 | `./docs/PHASES/P00_ENV.md` |
| 1425 | 2026-12-14 10:59 | `./docs/PHASES/P01_PROJ.md` |
| 1383 | 2026-12-14 10:59 | `./docs/PHASES/P02_CORE.md` |
| 1375 | 2026-12-14 10:59 | `./docs/PHASES/P03_DB.md` |
| 1421 | 2026-12-14 10:59 | `./docs/PHASES/P04_AUTH.md` |
| 1350 | 2026-12-14 10:59 | `./docs/PHASES/P05_ORG.md` |
| 1346 | 2026-12-14 10:59 | `./docs/PHASES/P06_HR.md` |
| 1382 | 2026-12-14 10:59 | `./docs/PHASES/P07_EQ.md` |
| 1362 | 2026-12-14 10:59 | `./docs/PHASES/P08_INV.md` |
| 1350 | 2026-12-14 10:59 | `./docs/PHASES/P09_ASG.md` |
| 1381 | 2026-12-14 10:59 | `./docs/PHASES/P10_STK.md` |
| 1355 | 2026-12-14 10:59 | `./docs/PHASES/P11_MNT.md` |
| 1336 | 2026-12-14 10:59 | `./docs/PHASES/P12_REP.md` |
| 1337 | 2026-12-14 10:59 | `./docs/PHASES/P13_BKP.md` |
| 1344 | 2026-12-14 10:59 | `./docs/PHASES/P14_QA.md` |
| 1357 | 2026-12-14 10:59 | `./docs/PHASES/P15_REL.md` |
| 1390 | 2026-12-14 10:59 | `./docs/PHASES/P16_AI.md` |
| 65331 | 2026-12-14 11:31 | `./docs/SOURCE_BASELINE/HEM_Bo_ho_so_thiet_ke_va_trien_khai_ky_thuat.md` |
| 68399 | 2026-12-14 11:31 | `./docs/SOURCE_BASELINE/Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` |
| 65331 | 2026-12-14 11:31 | `./docs/SOURCE_BASELINE/MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` |
| 344 | 2026-12-14 11:31 | `./docs/SOURCE_BASELINE/SHA256SUMS.txt` |
| 3332 | 2026-12-14 11:31 | `./docs/SPECIFICATIONS/02_TERMUX_ANDROID_ENVIRONMENT_ADAPTATION.md` |
| 9738 | 2026-12-14 11:31 | `./docs/SPECIFICATIONS/03_DATABASE_IMPLEMENTATION_SPEC.md` |
| 3695 | 2026-12-14 11:31 | `./docs/SPECIFICATIONS/04_UI_SCREEN_AND_INTERACTION_SPEC.md` |
| 20381 | 2026-12-14 11:31 | `./docs/SPECIFICATIONS/05_BUSINESS_RULES_AND_END_TO_END_FLOWS.md` |
| 17836 | 2026-12-14 11:31 | `./docs/SPECIFICATIONS/06_ARCHITECTURE_SECURITY_AND_SERVICE_BOUNDARIES.md` |
| 4561 | 2026-12-14 11:31 | `./docs/SPECIFICATIONS/07_TEST_CASES_EVIDENCE_AND_ACCEPTANCE.md` |
| 152 | 2026-12-14 11:31 | `./progress/BLOCKED.md` |
| 100 | 2026-12-14 11:31 | `./progress/BUGS.md` |
| 52 | 2026-12-14 11:31 | `./progress/COMPLETED.md` |
| 478 | 2026-12-14 11:31 | `./progress/DASHBOARD.md` |
| 50 | 2026-12-14 11:31 | `./progress/IN_PROGRESS.md` |
| 176 | 2026-12-14 11:31 | `./progress/TEST_RESULTS.md` |
| 138 | 2026-12-14 11:31 | `./progress/TODO.md` |
| 28699 | 2026-12-14 11:31 | `./progress/status.json` |
| 1020 | 2026-12-14 11:31 | `./reports/PROGRESS_REPORT_TEMPLATE.md` |

### 1.4 Kiểm tra SHA256 nguồn (đối chiếu được)

Lệnh: `sha256sum docs/SOURCE_BASELINE/*` và so với `SHA256SUMS.txt`.

| Tệp | SHA256 (tính thực tế) | SHA256 trong SHA256SUMS.txt | Kết quả |
|---|---|---|---|
| `HEM_Bo_ho_so_thiet_ke_va_trien_khai_ky_thuat.md` | `f710a399292f9fac12490b1ba71e3b2c1eb2e3bf09ac2edc41166aab9ca50fd9` | `f710a399...` | KHỚP |
| `Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` | `5e022e4aed84116002c063b2171d647a318a3828388ad8e569085e4d31740aa6` | `5e022e4a...` | KHỚP |
| `MASTER_SPEC_AND_IMPLEMENTATION_PLAN.md` | `f710a399292f9fac12490b1ba71e3b2c1eb2e3bf09ac2edc41166aab9ca50fd9` | `f710a399...` | KHỚP |
| `SHA256SUMS.txt` | `da1789e1...` | (tự thân, không tự liệt kê) | Đọc được |

Quan sát bổ sung: hai tệp `.md` có SHA256 giống hệt nhau => nội dung byte-for-byte trùng nhau (xem báo cáo 02).

### 1.5 Khả năng đọc DOCX

- Tệp: `docs/SOURCE_BASELINE/Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` (68.399 bytes).
- Công cụ: `python-docx`/`lxml` **không cài** trong môi trường. Tuy nhiên DOCX là container ZIP (đọc được bằng `unzip`).
- Phương pháp đã dùng (chỉ đọc): `unzip -p ... word/document.xml | python3 (xml.etree.ElementTree stdlib)`.
- Kết quả trích xuất: **1727 đoạn văn bản**, **3 bảng**, **99.151 ký tự**; nhận diện được **112 mã task** (`ENV|PROJ|CORE|DB|AUTH|HR|ORG|EQ|INV|ASG|MNT|DOC|REP|BKP|AUD|UI|QA|REL|AI`-NNN).
- Kết luận: **DOCX đọc được bằng phương pháp trích XML**. Không cần cài thêm gói. Không suy diễn nội dung ngoài phần trích được.

## 2. NHẬN ĐỊNH

- Bộ hồ sơ có cấu trúc thư mục đúng các nhóm yêu cầu, nhưng `docs/SPECIFICATIONS/` bắt đầu từ 02 (không có 01) — cần xác nhận có thiếu tệp hay là cách đánh số có chủ đích.
- `docs/AUDIT/TEST_REPORTS/RELEASE` trống là phù hợp với trạng thái "chưa triển khai/chưa kiểm thử".
- Không có `.git` trong `~/HEM` là rủi ro quản trị phiên bản (ảnh hưởng quy trình checkpoint trong EXECUTION/CONTROL).

## 3. ĐỀ XUẤT

- Giữ nguyên toàn bộ 60 tệp hiện có; mọi bổ sung chỉ tạo mới trong `docs/AUDIT/` (đang thực hiện).
- Xác nhận với chủ dự án về việc thiếu `SPECIFICATIONS/01_*` và việc khởi tạo Git (chỉ khi được phép).

## 4. HẠN CHẾ / ĐIỂM CHƯA CHỨNG MINH

- Không kiểm tra chữ ký số/hash ngoài SHA256 đã cung cấp.
- Không mở DOCX bằng ứng dụng Office (không có trong môi trường); chỉ trích XML.
- Không khẳng định "đã đọc hết ý nghĩa nghiệp vụ từng dòng DOCX" ngoài các phần trích dẫn được; chi tiết task-level trong DOCX cần đối chiếu khi lập phiếu task.
