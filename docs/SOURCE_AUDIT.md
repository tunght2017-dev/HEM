# HEM source and repository audit

**Snapshot:** 2026-12-17, verified checkpoint `e14b369`
**Repository:** `tunght2017-dev/HEM`
**Audited worktree:** `animated-tribble`, HEAD `e14b369`
**Scope:** read-only inspection. No branches were switched, fetched, merged, or modified during the audit.

## Git and review state

| Item | Observed state |
|---|---|
| Current branch | `animated-tribble`; clean worktree before this audit |
| `origin/main` | `c54df03`; PWA source baseline |
| `origin/master` | `66b9ff7`; separate Flutter/SQLite and Python source tree |
| Other remote branch | No `feature/erp-upgrade` ref in the remote heads observed |
| Main/master history | GitHub compare reports no common ancestor; the branches have not been treated as interchangeable |
| PR | #1, `animated-tribble` → `main`, OPEN; no merge performed |
| Latest observed PWA Actions run | `50024086255`, `action_required`, zero jobs; no runner test result |

No remote, branch, credential, or Actions setting was changed.

## Source on the assigned branch

The current branch is a small PWA: `index.html`, `manifest.json`, `service-worker.js`, two icons, and Node tests. `.github/workflows/pwa-tests.yml` runs `node --test tests/*.test.js`, requests only `contents: read`, and disables persisted checkout credentials.

Observed PWA behavior:

- Dashboard shows counts for local personnel and tasks.
- Tasks can be added, listed, and deleted in browser `localStorage`.
- Personnel records use the existing `name` and `position` fields; add/edit/search/sort are implemented in the PWA branch.
- Settings displays basic application information and exports local data.
- Organization, documents, assets, reports, and user-management destinations remain future-module placeholders.
- The Service Worker provides the cached application shell; there is no SQL database or automatic backup/synchronization.

The branch has no `pubspec.yaml`, `lib/`, `android/`, `windows/`, `integration_test/`, SQLite schema, or database migrations. It has no authentication, authorization, workflow engine, inventory ledger, or ERP repository layer. `README.md` is only a brief project description.

Local regression evidence at this snapshot: `node --test tests/*.test.js` passed **16/16** (11 personnel, 5 Service Worker). This is a local Node run, not an Actions runner or Android-device test.

## Other source found on remote `master` (read-only)

The remote tree contains an Android project, `pubspec.yaml`, Flutter files under `lib/`, two Dart test files, and a Python application under `src/hem/`. It does not contain a `windows/` directory or `integration_test/` in the tree inspected.

The Flutter manifest declares Dart/Flutter and packages including `sqflite`, `path_provider`, and `crypto`. `lib/db/app_db.dart` opens a version-1 SQLite database, enables foreign keys, creates tables and indexes, and has an `oldV < 1` creation path; no later versioned upgrade path was observed in that file. Flutter tests cover a basic seed/login/stock/assignment flow and password hashing.

The Python application has its own SQLite schema, repository, authentication service, and local UI/server entry point. Its employee, inventory, and assignment tests use temporary databases. The Flutter and Python schemas are separate implementations with overlapping but non-identical table/field structures. A Flutter report-screen note describes a local WebView/server arrangement; this does not establish a verified standalone Android architecture.

The tree contains real source files, but no tests/build were run from `master`: the current worktree was not switched, and Flutter/Dart are not installed here. Presence of files is not evidence that the branch builds or satisfies the ERP requirements. The `master` APK workflow is a release build that provisions toolchains/dependencies; it was not run or copied.

## Documents and packaged materials

| Material | Finding |
|---|---|
| `HEM_OWNER_DECISION_PACK.md` | Present on the assigned branch; records unresolved decisions and prior branch/CI findings |
| `progress/STATUS.md`, `progress/DECISIONS.md` | Present; the status is updated separately from source task status |
| `HEM_TECHNICAL_SUPPLEMENT_V1.zip` | Present; contains 26 entries, including the task catalog, source specifications, decision register, task cards, status JSON, and a DOCX |
| Source master-plan Markdown copies inside the ZIP | Two copies are byte-identical; SHA-256 agrees with the archive manifest |
| DOCX task cards / archived `status.json` | 112 unique task cards, all required card headings present; archived status has 112 `NOT_STARTED` tasks |
| DOCX dependency reference | `HR-007` names `ORG-005` as a prerequisite, but no `ORG-005` task card exists in the DOCX or 112-task catalog; do not invent that task |
| `HEM_Ke_hoach_Thiet_ke_va_Lo_trinh_Xay_dung_Chi_tiet.pptx` | Present; 68-slide design/roadmap deck |
| `HEM-Release-apk.zip` | Contains one APK only; source revision, build provenance, and relationship to either branch are unverified |
| `09_IR_SCHEMA.md` | Describes an OCR/document intermediate representation and references `document_ir`; it is not evidence of an ERP SQLite schema |
| `HEM - Quản lý ngoại tuyến Android.mht` | Saved web-page archive, not native application source |
| `HEM_ENTERPRISE_ERP_HANDOVER.md` | `DOCUMENT_NOT_FOUND` in the assigned branch |
| `OPEN_DECISIONS.md` | `DOCUMENT_NOT_FOUND` by that name; the active decision list is `progress/DECISIONS.md` and the supplement's decision register |
| `docs/` on the assigned branch | `DOCUMENT_NOT_FOUND` before this audit; source documents are packaged in ZIP and the remote `master` branch has a separate `docs/` tree |

The supplement describes older assumptions (Flutter/SQLite, no v1 sync, hybrid tracking) as closed, while its decision register marks related decisions OPEN. The current owner directive explicitly confirms Flutter/Dart, native SQLite, Android phone/tablet, Windows support, offline-first operation, future Server–Client/LAN expansion, and Vietnamese UI. It does **not** resolve initial device topology, equipment tracking mode, build host/Termux feasibility, or the remaining business decisions.

## Environment and execution limits

The current environment has Node and Java, but no `flutter`, `dart`, `adb`, `sdkmanager`, or `gradle` executable. No SDK, package, or tool was installed. No APK was built. The GitHub Actions workflow remains gated (`action_required`, no jobs), so remote CI evidence is unavailable.

## Risks and implementation boundaries

1. Do not copy or merge `master` into the assigned branch: it has no common ancestor with `main`, and its runtime/build behavior has not been verified here.
2. Do not build an ERP schema or migration from the remote schema or `09_IR_SCHEMA.md`; decision and migration gates remain open.
3. Keep PWA and Flutter acceptance separate. PWA personnel tests do not satisfy the Flutter task cards or ERP module acceptance.
4. Do not treat the packaged APK as a reproducible build.
5. Before using master-branch code, review its mixed Flutter/Python architecture, database divergence, seed/auth behavior, and build workflow as a separately authorized task.
