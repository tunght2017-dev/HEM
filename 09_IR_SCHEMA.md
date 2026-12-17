# 09_IR_SCHEMA — Document Intermediate Representation

| Mục | Giá trị |
|---|---|
| Mã tài liệu | IR-AIDOC-09 |
| Phiên bản | 1.0 |
| Ngày cập nhật | 2026-12-15 |
| Trạng thái | VERIFIED |
| Nguồn yêu cầu | REQ-F08 |
| Phụ thuộc | 06_MODULE_SPECIFICATIONS (MOD-11), 11_DOCX_FIDELITY_SPEC |

## 1. Cấu trúc

`document_ir.build_document_ir(legacy)` tạo IR gồm:

- `schema_version`, `document_id` (sinh xác định từ dữ liệu), `source` (ảnh nguồn nếu có);
- `regions[]` theo thứ tự đọc: `text` (role: `text_above_tables`, `text_between_tables`,
  `text_below_table`), `table` (id `p{page:03d}-table-{n:04d}`), có thể kèm vùng khác khi mở rộng;
- Mỗi ô: id `p{page:03d}-t{table:02d}-c{index:04d}`, `row`/`col`, `rowspan`/`colspan`,
  `text`, `text_without_diacritics`, `diacritic_marks`, `confidence`, `needs_review`,
  `is_empty`, `empty_evidence`, `merged`, `handwriting_raw` (nếu có);
- Mỗi dòng văn bản: text + dấu diacritic analysis + gợi ý thiếu dấu (trạng thái pending_review).

`validate_document_ir` kiểm tra schema tối thiểu; `legacy_data_from_ir` chiếu
ngược về legacy data **không mất** bảng phụ và văn bản giữa các bảng
(đã kiểm chứng bằng test round-trip đa bảng đợt F3).

## 2. Bất biến

1. Thứ tự regions = thứ tự đọc; exporter ghi theo thứ tự này (văn bản trên →
   bảng 1 → văn bản giữa → bảng 2 … → văn bản dưới).
2. Ô đã gộp chỉ xuất hiện một lần ở ô gốc (`merged` chỉ các ô bị ô gốc bao phủ); vspan/gridSpan trong DOCX từ rowspan/colspan.
3. Ô trống hình học: `is_empty=True` kèm `empty_evidence` (số pixel mực, diện tích tối);
   ô có mực nhưng không đọc được: marker `UNREADABLE_MARKER` + `needs_review`.
4. OCR confidence 100.0 và needs_review=False chỉ dành cho correction do người dùng xác nhận.
5. IR không chứa quyết định thay dấu nào ngoài bằng chứng OCR + sửa cơ học đã ghi trong `safe_corrections_applied`.

## 3. Tương thích

Exporter và verifier hiện đọc legacy data; IR là lớp chuẩn hoá để các bộ
phận khác (review UI, sync tương lai) dùng mà không phụ thuộc legacy.
Đổi schema phải tăng `schema_version` và giữ đường chiếu ngược.
