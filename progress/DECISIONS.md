# HEM Decisions Awaiting Project Owner

All decisions below remain OPEN in the checked-in HEM decision register. This list is a request for confirmation, not a proposal or a record of approval. No option has been selected on the owner's behalf.

## Architecture and security decisions

| ID | Decision required |
|---|---|
| D-001 | One device with independent local data, or multiple devices sharing data? |
| D-002 | One warehouse or multiple warehouses; are sub-warehouses/locations needed? |
| D-003 | Track equipment individually by serial/asset, by quantity, or both? |
| D-004 | Store employee/equipment photos or other images? |
| D-005 | Import initial or ongoing data from Excel? |
| D-006 | Which approved forms are required for handover/return? |
| D-007 | Backup method, storage location, and retention count? |
| D-008 | Require an app lock/session timeout; what policy? |
| D-009 | Which password hashing and Android secure-storage approach is approved? |
| D-010 | Approve Flutter/Dart and the Android build approach, including whether direct Termux builds are in scope? |

## Product and operational questions

| ID | Decision required |
|---|---|
| Q-01 | Is data for one independent device or shared across multiple devices? |
| Q-02 | Local-only, LAN, or cloud; who administers any server? |
| Q-03 | Android only, or is Windows desktop required? |
| Q-04 | Internal login, or no login for the initial version? |
| Q-05 | Confirm the proposed ADMIN/MANAGER/DATA_ENTRY/VIEWER roles and department-level data scope? |
| Q-06 | Which employee fields are required, optional, or must not be collected? |
| Q-07 | Employee statuses and permitted status transitions? |
| Q-08 | Confirm individual-asset, quantity-based, or hybrid equipment tracking? |
| Q-09 | Asset-code rules; should existing codes be retained? |
| Q-10 | Number of warehouses, hierarchy, and location model? |
| Q-11 | Which units are used, and are fractional quantities allowed? |
| Q-12 | Which inventory/assignment/stocktaking operations require a second approver? |
| Q-13 | Are existing handover, return, or stocktaking form templates available and authoritative? |
| Q-14 | Required report formats/templates (Excel/PDF or other)? |
| Q-15 | Allowed attachment types and maximum file sizes? |
| Q-16 | Manual/automatic backup, destination, and retention policy? |
| Q-17 | Excel import, manual entry, or both? |
| Q-18 | Expected counts of employees, assets, and annual transactions? |
| Q-19 | Approved app name, logo, colors, and organization name? |
| Q-20 | What may AI do in the app, and confirm that it must not make personnel decisions? |

## Implementation gate

Do not resolve these questions by inference from examples or draft documents. Record the owner's confirmed choice and its scope before implementing dependent schema, access control, workflows, data collection, synchronization, backup, or release decisions. Independent maintenance and test work may continue.
