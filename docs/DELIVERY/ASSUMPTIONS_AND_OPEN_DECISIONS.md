# Assumptions & Open Decisions (HEM MVP)

## Open (NOT approved by user)
D-001..D-010 remain OPEN/NEED_USER_CONFIRMATION (see docs/AUDIT/05_DECISION_REGISTER_REVIEW.md). No decision was auto-approved.

## Safe MVP assumptions used in code (reversible)
- Single-device, offline-first, local SQLite (`data/hem.db`).
- Default single warehouse seeded (`KHO-CHINH`); schema supports multiple warehouses.
- Equipment tracking default QUANTITY (field exists for SERIAL mode later).
- Basic roles seeded (ADMIN/MANAGER/STAFF/VIEWER); fine-grained permission matrix still OPEN.
- Default admin created only when DB has no users: `admin` / `Admin@123`; `must_change_password=1` enforced at login redirect.
- No cloud sync, no external data upload.
- Backup: manual file copy of `data/hem.db` when app stopped (documented). Restore = replace DB file after backup.

## Not implemented as native APK
- Native Android/Flutter APK not built due to missing/insufficient on-device Android toolchain (see APK_BUILD_BLOCKER_REPORT.md).
