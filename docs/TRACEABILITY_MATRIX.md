# HEM requirement-to-code traceability

**Snapshot:** 2026-12-17. This is an initial matrix, not a claim of full ERP coverage or owner acceptance.

## Status interpretation

- `CONFIRMED`: explicitly stated by the owner.
- `EVIDENCED`: found in source.
- `EXISTING_UNVERIFIED`: source exists, but behavior was not verified.
- `DESIGNED`: requirement/specification exists; implementation is not established.
- `IMPLEMENTED`: code exists but required tests have not all run.
- `TESTED`: the mapped behavior passed the named local test; not `APPROVED`.
- `OPEN` / `BLOCKED`: needs a decision, dependency, or environment not available.

`PWA-HR-*` and `PWA-SW-*` below are trace IDs introduced by this matrix for owner-directed PWA work; they are not IDs from the source supplement.

## Owner-directed behavior with direct code/test evidence

| Requirement ID | Source and requirement | Confirmation | Module/task | Source files | Test cases and actual result | Acceptance |
|---|---|---|---|---|---|---|
| PWA-SW-001 | Owner instructions; isolate HEM cache cleanup and provide explicit offline cache-miss behavior | CONFIRMED | PWA Service Worker | `service-worker.js` | `tests/service-worker.test.js`: 5/5 pass | TESTED; not APPROVED |
| PWA-HR-EDIT-01 | Owner instruction; edit existing personnel using only current `name`/`position`, validate name, preserve other properties and drafts | CONFIRMED | PWA personnel | `index.html` | `tests/personnel.test.js`: add, update/preserve extras, validation, draft/cancel cases pass | TESTED for this PWA subset; not full HR-FR-004 |
| PWA-HR-SEARCH-01 | Owner instruction; case-insensitive search by current name/position, live update, clear, no-results, no storage writes | CONFIRMED | PWA personnel list | `index.html` | `tests/personnel.test.js`: name/position, mixed case, no results, clear/storage, add/edit compatibility pass | TESTED for this PWA subset; not full permission-scoped SEARCH |
| PWA-HR-SORT-01 | Owner instruction; original order plus name/position A-Z and Z-A, case-insensitive, combined with search and no source mutation | CONFIRMED | PWA personnel list | `index.html` | `tests/personnel.test.js`: all four modes, default/toggle, search combination, localStorage preservation, add/edit compatibility pass | TESTED for this PWA subset; not APPROVED |

Latest local evidence: `node --test tests/*.test.js` passed 16/16 (11 personnel, 5 Service Worker). GitHub Actions run `50024086255` is `action_required` with zero jobs; no CI runner result exists.

## Source ERP requirements and current coverage

The source IDs and titles are from the supplement's `05_BUSINESS_RULES_AND_END_TO_END_FLOWS.md`. The listed task IDs are the original 112-task catalog. Current PWA work is not counted as completing Flutter task cards.

| Requirement ID(s) | Requirement scope | Source task mapping | Current branch evidence / test | Status / acceptance |
|---|---|---|---|---|
| AUTH-FR-001–004 | Login, logout, password change, user/role administration | AUTH-001–007 | No PWA authentication/authorization; no mapped tests | BLOCKED |
| DASH-FR-001–002 | ERP KPI cards and authorized navigation | CORE-008 | PWA shows local task/personnel counts and static menu; not role/scope-backed | EXISTING_UNVERIFIED for PWA only; ERP BLOCKED |
| HR-FR-001 | Employee list with code/name, unit/position/status filters, sorting, bounded loading | HR-001, HR-003 | PWA name/position search and sort tested; no employee code, org/status filters, repository, pagination, or scope | BLOCKED for full requirement |
| HR-FR-002 | Validated employee creation with approved fields | HR-001, HR-002 | PWA add stores only existing `name`/`position`; no approved ERP field set | BLOCKED for full requirement |
| HR-FR-003 | Detail view with work, assignment, history, and permission-aware fields | HR-005 | No PWA detail view | BLOCKED |
| HR-FR-004 | Authorized update, history, and concurrent edit protection | HR-002, HR-004, HR-006 | PWA edits existing `name`/`position` and preserves unknown properties; no history/version/auth | BLOCKED for full requirement |
| HR-FR-005–006 | Employment status lifecycle and work history | HR-006, HR-007 | Not present on assigned branch; field/status decisions remain open | BLOCKED |
| ORG-FR-001–003 | Organization, positions, employee transfer | ORG-001–004, HR-007 | PWA destinations are placeholders; no organization data model | BLOCKED |
| EQ-FR-001–005 | Equipment catalog, lookup, detail, categories, condition/status | EQ-001–005 | PWA destination is a placeholder; tracking mode D-003/Q-08 open | BLOCKED |
| INV-FR-001–006 | Warehouses, receipt, issue, transfer, ledger, adjustments | INV-001–009 | PWA destination is a placeholder; D-002/D-003 and Q-10–Q-12 open | BLOCKED |
| ASG-FR-001–003 | Handover, return, history | ASG-001–004 | No PWA implementation; dependent equipment/stock rules open | BLOCKED |
| STK-FR-001–004 | Stocktake, count, reconciliation, close | INV-008 and QA tasks | No PWA implementation | BLOCKED |
| MNT-FR-001–004 | Maintenance/repair request, lifecycle, schedule, history | MNT-001–004 | PWA destination is a placeholder | BLOCKED |
| C10 DOC | Attachment type/size/storage/access and backup behavior | DOC-001–002 | No attachment service in PWA | BLOCKED by D-004/Q-15 |
| C11 REP | Scoped reports and approved exports | REP-001–005 | PWA report destination is a placeholder; export formats/scope open | BLOCKED |
| C12 SEARCH | Permission-limited multi-filter search and clear/no-results | Module task cards | PWA name/position substring search is tested; no permission scope or multi-field ERP filters | BLOCKED for full requirement; PWA subset TESTED |
| C13 AUDIT | Actor/action/entity/time/result and permitted before/after details | AUD-001 | No PWA audit log | BLOCKED |
| C14 BKP | Consistent backup, verification, staged restore | BKP-001–005 | PWA export is not a verified backup/restore mechanism; D-007/Q-16 open | BLOCKED |

No ERP requirement in this matrix is marked `APPROVED`. Test results refer only to the actual local Node suite; the remote Flutter/Python tests were not run.
