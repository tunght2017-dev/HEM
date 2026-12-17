# HEM Enterprise ERP — Owner Decision Pack

**Purpose:** collect the unresolved product and architecture decisions that block safe ERP implementation. This is a decision request, not approval of any option. No answer has been selected on the owner's behalf.

**Repository snapshot reviewed:** `main` at `c54df03`; implementation branch `animated-tribble` at `adcde92`; PR #1 is OPEN against `main`. No branch was switched, no source was merged, and `main` was not changed during this review.

## 1. Executive summary

- The current `main` branch is a small HTML/CSS/JavaScript PWA. It is not a Flutter application and does not contain an SQLite database.
- A separate `master` branch contains a Flutter/SQLite application and an APK workflow. GitHub reports no common ancestor between `main` and `master`. That source has not been imported or verified as the current product baseline.
- The source DOCX calls Flutter/Dart, local SQLite, no multi-device sync in v1, and hybrid individual/quantity equipment tracking “decisions and assumptions already closed.” The later technical supplement marks related D-001, D-003, and D-010 OPEN. The current owner instructions also say not to resolve OPEN decisions automatically. The owner must confirm whether those original assumptions still apply.
- Current PWA code and its Service Worker have local unit tests and a Chrome smoke test. GitHub Actions runs for the PWA test workflow returned `action_required` with no jobs; remote CI is **not PASSED**.
- The project is not ready for ERP schema/migration, business-module implementation, or APK build until the blocking decisions below are confirmed.

## 2. Verified repository, application, and CI state

### Current source on `main`

The root contains the PWA source (`index.html`, `manifest.json`, `service-worker.js`, icons), a short README, `themes.xml`, a document IR schema, a design presentation, a saved webpage, and two archives (`HEM_TECHNICAL_SUPPLEMENT_V1.zip`, `HEM-Release-apk.zip`). The APK archive contains `app-release.apk`; its source revision and relationship to the PWA are unverified.

The PWA currently provides:

| Area | Verified implementation |
|---|---|
| Dashboard | Counts personnel and tasks, including completed/pending tasks |
| Tasks | Add, list, and delete records in browser `localStorage` |
| Personnel | Add and list basic name/position records in browser `localStorage` |
| Settings | Displays basic app/storage information and exports tasks/personnel as JSON |
| Other menu entries | Organization, Documents, Assets, Reports, and User Management show a planned/future placeholder |
| Offline | Service Worker caches the static app shell; task/personnel data is browser-local, not shared or backed up automatically |

No login, permission enforcement, SQL database, migration, sync service, inventory ledger, or ERP workflow is present on `main`.

### PWA verification actually run

- `node --test tests/*.test.js`: **5 passed**. Coverage: stale HEM cache cleanup is isolated; cached offline GET; online GET; uncached offline GET returns 503; non-GET is not intercepted.
- `node --check service-worker.js`: passed.
- `node --check tests/service-worker.test.js`: passed.
- `git diff --check`: passed.
- Chrome Headless 159 smoke test on an isolated temporary profile: dashboard rendered; Service Worker became active and controlled the page; a task remained in `localStorage` after a normal reload with the browser network set offline; the offline reload rendered the dashboard.
- Browser viewport smoke check: all nine menu destinations rendered their heading at 390×844, 1024×768, and 1440×900, with no document-level horizontal overflow. A basic personnel add was visible in the list and stored in the temporary profile.

These are local browser checks, not Android-device tests. The browser test data was synthetic and isolated; it did not touch project or user data. No accessibility, real-device, or automated browser test suite was run.

### CI and APK workflow status

- The current branch contains `.github/workflows/pwa-tests.yml`. It has `contents: read`, disables persisted checkout credentials, runs the existing Node tests, and does not install project dependencies or SDKs.
- GitHub Actions runs `50016719431` (pull request) and `50016705530` (push) for head `adcde92` concluded `action_required`; no jobs started. Earlier PR run `50016241722` has the same result. Treat this as **BLOCKED pending repository approval/policy action**, not a failed or passed test run.
- Current GitHub-hosted runner test result: **not available**.
- On the separate `master` branch, `.github/workflows/build-apk.yml` sets up Java 17 and Flutter 3.24.5, runs `flutter pub get`, analyze/tests, and builds/uploads a **release** APK. It downloads toolchains/dependencies and is not adopted or copied. It does not satisfy the requested debug-only build gate.
- In the current local environment, Node v26.13.1 and Chrome are available. `flutter`, `dart`, `adb`, `sdkmanager`, and `gradle` were not found. A Java executable exists, but its version was not verified. No APK was built.

## 3. Source and document gaps or conflicts

| Evidence | Finding and decision impact |
|---|---|
| `Ke_hoach_trien_khai_chi_tiet_Quan_ly_nhan_su_thiet_bi.docx` inside the supplement ZIP | Calls Flutter/Dart, SQLite local-first, no sync in v1, and hybrid equipment tracking previously closed assumptions. |
| `01_DECISION_REGISTER_AND_SOURCE_QUESTIONS.md` inside the same ZIP | Marks D-001, D-003, D-010 and the related product questions OPEN. The owner must explicitly reconcile this with the older source assumptions. |
| `00_DOCUMENT_AUTHORITY_AND_CROSSWALK.md` inside the ZIP | Says 34 older HEM documents exist under MASTER_PLAN/PHASES/ACCEPTANCE, but those are not separate tracked files in the current repository inventory. Do not treat referenced absent files as present. |
| `README_APPLY_VI.md` and progress files inside the ZIP | Describe the supplement as proposed and record that application tests/source were absent when the package was assembled. These are historical package records, not evidence about the current GitHub runner. |
| `09_IR_SCHEMA.md` | Describes an OCR/document intermediate representation and references `AiDocumentManager`; its relationship to the ERP requirements is unconfirmed. Do not use it as the ERP database schema without owner confirmation. |
| `HEM - Quản lý ngoại tuyến Android.mht` and PWA source | The saved page and current source show a browser PWA. “Android” in its title does not establish a native Android application. |
| `HEM-Release-apk.zip` | Contains a binary APK but no source/build provenance. It cannot establish that the current PWA or a particular Flutter branch produced it. |
| Source-plan task order vs dependency graph | The DOCX phases place HR before ORG, while employee schema references departments/positions. The implementation sequence should resolve ORG/reference data before full HR integration, or explicitly split independent HR work. This ordering needs to be reconciled in the task plan. |
| UI specification vs current PWA | The draft UI specification calls for Vietnamese; the current HTML/UI is English. Confirm whether the draft requirement is authoritative for the PWA or only for the future ERP UI. |

## 4. Architecture and implementation proposal — not approved

These are design options and consequences for owner review, not a platform choice.

| Option | Benefits | Costs / risks |
|---|---|---|
| Continue the current PWA | Reuses the only source currently on `main`; lowest immediate disruption | Current `localStorage` is browser-scoped and not SQLite; native Android integration and Windows packaging need separate design |
| Adopt Flutter/SQLite | Matches the proposed architecture in the source documents and can target Android, with a possible Windows path | Requires confirming D-010 and verifying the separate `master` code; PWA behavior/data need an explicit parity and migration plan; histories have no common ancestor |
| PWA client plus future native/server components | Preserves browser access and allows later expansion | Creates multiple clients/storage paths and requires an approved server, identity, synchronization, conflict-resolution, and support model |

If a native/local-first architecture is confirmed, the technical proposal is a layered presentation → use-case/application → domain → data design, with SQLite behind repositories, foreign keys enabled, versioned non-destructive migrations, transactional inventory operations, and repository/use-case permission checks. A future sync boundary may be represented by interfaces only after the owner chooses a multi-device model; no sync engine or schema is proposed here.

Security/test proposal: agree on authentication/session and password-storage requirements first; enforce permissions below the UI; keep secrets and personal data out of logs/test fixtures; test denied actions as well as allowed actions. Use unit, database/repository, widget, integration, regression, offline/restart, backup/restore, and manual phone/tablet tests. Do not claim module acceptance without command, exit code, actual result, and evidence.

No business schema or migration has been created or run.

## 5. Proposed order for the 112 source tasks

The supplement task catalog marks all 112 tasks `NOT_STARTED`. The DOCX named in the archive says its individual task cards contain the detailed allowlist and acceptance steps; consult those cards before executing each task. The ordering below is a dependency proposal, not approval or a status change. Counts sum to 112.

| Order | Task group(s) and count | Main dependency / gate | Acceptance evidence |
|---:|---|---|---|
| 0 | ENV-001–010 (10) | Inspect the actual approved build environment; do not install tools | Version/capability report with command and exit code; clearly record missing tools |
| 1 | PROJ-001–006 (6), CORE-001–008 (8) | Platform/scope confirmation before Flutter skeleton; preserve the current PWA | App smoke test, error/empty states, responsive phone/tablet layouts, navigation test |
| 2 | DB-001–008 (8) | Schema, tracking model, device topology, and data rules confirmed before migration | Reviewed data dictionary/schema, FK/constraints, versioned migration tests, rollback/integrity tests on test DB |
| 3 | AUTH-001–007 (7) | D-008/D-009 and Q-04/Q-05 confirmed; DB foundation available | Permission matrix, login/session tests, no plaintext password, denied-action tests |
| 4 | ORG-001–004 (4), HR-001–008 (8) | Organization references and Q-06/Q-07 confirmed; preserve source ordering conflict | CRUD/query/validation/history tests, department/position FK and transfer tests, authorized exports |
| 5 | EQ-001–005 (5), INV-001–009 (9) | D-002/D-003, Q-08–Q-12 confirmed | Tracking mode per item, ledger-derived balances, atomic/idempotent movements, no negative stock, balanced transfers, stocktake does not silently adjust |
| 6 | ASG-001–004 (4), MNT-001–004 (4) | HR/EQ/INV repositories and approval/status rules confirmed | Issue/return/history and maintenance lifecycle tests; unavailable equipment cannot be assigned |
| 7 | DOC-001–002 (2), REP-001–005 (5), BKP-001–005 (5), AUD-001 (1) | D-004/D-006/D-007, Q-13–Q-17, access/retention rules confirmed | Attachment integrity/access tests; report fixture accuracy/permission tests; backup verification and isolated restore; audit completeness without secrets |
| 8 | UI-001–004 (4), QA-001–007 (7) | Run throughout features; full-suite gate after module integration | Phone/tablet/accessibility/Vietnamese checks; FLOW-001–010, offline/restart, performance threshold approved first, backup/restore and regression evidence |
| 9 | REL-001–006 (6) | Approved platform, QA, package/version/signing policy, and explicit release gate | Debug install/smoke test, data-preserving upgrade, artifact verification; release only with owner approval |
| 10 | AI-001–009 (9) | Optional developer tooling; do not make product acceptance depend on AI automation | Dry-run/allowlist tests, bounded execution, auditable results, explicit human approval |

**Dependency notes:** the source task catalog lists HR before ORG, but the schema references department/position records from employees; resolve this before task assignment. EQ-002 is an explicit decision task and blocks equipment/inventory detail until D-003/Q-08 are confirmed. DB migration tasks are blocked until the schema is approved. AI tooling is optional and must not bypass the one-task, allowlist, or approval controls in the source execution contract.

## 6. Owner decisions to confirm

### D-001–D-010

| ID | Choices or confirmation requested | Main impact |
|---|---|---|
| D-001 | One independent device; or multiple devices with shared data? Also answer Q-01/Q-02/Q-03 below. | Local database topology, sync/security boundary, backup, platform support |
| D-002 | One warehouse; multiple warehouses; or warehouses with sub-locations? | Warehouse schema, transfers, inventory reports |
| D-003 | Individual serialized assets; quantity-based stock; or hybrid with an explicit tracking mode per item? The older DOCX says hybrid; confirm whether that assumption remains valid. | Equipment model, ledger, assignment, stocktake |
| D-004 | Store employee/equipment images or no images? | Privacy, file storage, backup size, access controls |
| D-005 | Support Excel import (initial/ongoing) or manual entry only? | Mapping, validation, duplicate handling, rollback and import tests |
| D-006 | Which handover/return forms are authoritative, and which outputs are required (screen/PDF/print)? | Document fields, templates, export and printer behavior |
| D-007 | Manual/automatic backups; approved destination; retention count; encryption requirement? | Backup scheduling, storage permissions, restore and recovery tests |
| D-008 | Require app lock/session timeout? Confirm timeout, relock conditions, and logout behavior. | Session lifecycle, UI and local access policy |
| D-009 | Confirm approved password hashing and Android secure-storage requirements; should credentials be local-only? | Authentication implementation, dependencies, threat model |
| D-010 | Confirm Flutter/Dart as the implementation platform, and choose/approve the build host (Termux, Windows, or GitHub Actions). The source DOCX assumes Flutter; the current `main` is PWA and Termux build is unverified. | Source baseline, package/toolchain, Windows path, CI, porting and test plan |

### Q-01–Q-20

| ID | Owner answer needed (options are not preselected) | Main impact |
|---|---|---|
| Q-01 | One device or multiple devices? Cross-reference D-001. | Offline topology and sync |
| Q-02 | Local-only, LAN, or cloud? If a server is needed, who administers it? | Hosting, identity, sync, operations |
| Q-03 | Android only, or Windows desktop too? | Platform architecture and UI/build matrix |
| Q-04 | Login in the first version or no login? | Data exposure, setup flow, AUTH scope |
| Q-05 | Confirm the proposed ADMIN/MANAGER/DATA_ENTRY/VIEWER roles, or provide another matrix; define department data scope. | Authorization and test fixtures |
| Q-06 | Which employee fields are required/optional/forbidden? | HR schema, privacy, validation and exports |
| Q-07 | Which employee statuses and transitions are allowed? | HR workflow/history and reports |
| Q-08 | Individual, quantity, or hybrid asset tracking? Cross-reference D-003. | Equipment and inventory schema |
| Q-09 | Asset-code format; retain any existing codes? | Uniqueness, import, label/report compatibility |
| Q-10 | Warehouse count, hierarchy, and location detail? Cross-reference D-002. | Warehouse model and transfer rules |
| Q-11 | Which units apply, and are fractional quantities allowed? | Quantity precision, constraints, ledger arithmetic |
| Q-12 | Which receipts/issues/transfers/assignments/stock adjustments require a second approver? | Workflow states, audit and permissions |
| Q-13 | Are existing handover/return/stocktake forms available and authoritative? Cross-reference D-006. | Document fidelity and acceptance fixtures |
| Q-14 | Required report list and approved Excel/PDF/print templates? | Report queries, formatting, exports |
| Q-15 | Allowed attachment types, maximum size, and retention? | File validation, storage, backup and access control |
| Q-16 | Manual/automatic backup, destination, and retention? Cross-reference D-007. | Backup schedule and recovery |
| Q-17 | Excel import, manual entry, or both? Cross-reference D-005. | Import UI, validation, rollback and migration |
| Q-18 | Expected counts of employees, assets, and transactions/year? | Query bounds, indexes and measurable performance limits |
| Q-19 | Confirm app/organization name, logo, colors, and UI language. Current PWA is English; draft UI spec says Vietnamese. | Branding, localization and screen acceptance |
| Q-20 | What may AI do? Confirm whether AI is excluded from personnel decisions and what data must never be sent to a model. | Privacy, network boundary and AI controls |

### Suggested response format

For each answer, provide: **ID(s); confirmed choice in the owner's words; scope/version; any exception; approver/date.** Related IDs can be answered together (for example D-001/Q-01/Q-02), but list every ID covered. If an item remains undecided, explicitly leave it OPEN. The implementation agent must not infer the answer from draft examples.

## 7. Immediate next steps after this pack

1. Owner confirms/rejects the older DOCX assumptions and answers the D/Q items that gate the chosen first implementation phase.
2. Owner or repository administrator authorizes the blocked GitHub Actions run; verify a real runner result afterward.
3. Keep PR #1 OPEN for review. Do not merge it automatically.
4. After platform confirmation, verify and reconcile the chosen source branch before creating any project/DB scaffolding; do not wholesale import the unrelated-history `master` branch.
5. Before each implementation task, inspect Git status, read its full DOCX task card, define an allowlist, run the focused test, inspect the diff, and record actual evidence.
6. Do not create/migrate the business database, install SDKs, build APKs, sign, release, or change user data until their explicit gates are approved.
