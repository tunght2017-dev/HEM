# 04 – MA TRẬN TRUY VẾT YÊU CẦU → CODE → TEST → TIẾN ĐỘ

| Requirement/Module | Nguồn | Thiết kế | Task nguồn | Test/Flow | Bằng chứng cần lưu |
|---|---|---|---|---|---|
| AUTH | MASTER_SPEC C1/E4/E6 | DB users/roles/permissions; screen login/users | AUTH-* | FLOW-009, SEC-* | unit/widget/integration logs |
| DASH | C2/D3 | dashboard query + cards | CORE-008, REP-* | widget + query tests | screenshots/log |
| HR | C3/E4/G3 | employees/history | HR-* | FLOW-001 | repository/widget/history tests |
| ORG | C4/E4 | departments/positions | ORG-* | HR transfer tests | FK/tree-cycle tests |
| EQ | C5/E4/G2 | equipment/categories | EQ-* | assignment/inventory tests | uniqueness/status tests |
| INV | C6/E4/G1 | warehouses/docs/lines/ledger | INV-* | FLOW-002/005/006 | transaction/ledger evidence |
| ASG | C7/E4/G2 | assignments/lines | ASG-* | FLOW-003/004 | issue/return tests |
| STK | C8/E4/G4 | stocktaking sessions/lines | INV-008 / STK phase | FLOW-007 | snapshot/difference tests |
| MNT | C9/E4 | maintenance_records | MNT-* | FLOW-008 | lifecycle tests |
| DOC | C10/E4 | attachments | DOC-* | FLOW-010 | file integrity/permission tests |
| REP | C11/E5 | report queries/export | REP-* | report accuracy/permission | exported fixtures |
| SEARCH | C12 | bounded query/filter | module repositories | search/filter tests | query results |
| AUDIT | C13/E4 | audit_logs | AUD-001 | sensitive action tests | audit rows |
| BKP | C14/E4 | backup/restore | BKP-* | FLOW-010 | backup hash/restore compare |
| UI | D | shared widgets/layout | CORE-001..008, UI-* | widget/manual | phone/tablet screenshots |
| AI tooling | F/K | progress schema/tools | AI-* | safety tests | dry-run/audit logs |

## Quy tắc
Mọi FR/BR phải có ít nhất một task và test. Mọi task phải trỏ về requirement hoặc ghi rõ là infrastructure. Không chấp nhận task không có acceptance criteria. Không đánh dấu coverage 100% nếu chưa đối chiếu từng ID.
