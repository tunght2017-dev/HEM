# Build/Smoke Evidence (2026-12-14)

## Scope
- Workspace: `~/HEM` (only)
- Action: created runnable offline-first HEM app skeleton + core modules (no cloud, no install of system packages).

## Environment (observed)
- Device: HONOR CGA-W00 (MagicPad 3), Android 17 / API 37, arm64-v8a
- Java: OpenJDK 25.0.3 (javac present)
- Gradle 9.6.0 present
- Python 3.13.13 present
- aapt2 2.19 present, android.jar present at `/data/data/com.termux/files/usr/share/aapt/android.jar` (resource-only jar; no android classes)
- d8/r8/apksigner/zipalign/keytool present
- Flutter/Dart/adb/sdkmanager/ANDROID_HOME/ANDROID_SDK_ROOT: missing

## Build feasibility check (Termux ARM64)
- Java compile/run smoke: PASS (`javac` + `java` Hello).
- Native Android APK smoke via aapt2+android.jar: FAIL for this `android.jar` (aapt2 link error: "failed to load include path ... android.jar"; jar contains only AndroidManifest.xml/resources.arsc, no class stubs). NOT_TESTED further (no full Android SDK/platform on device; D-010 still OPEN).
- Decision for practical runnable app now: implement HEM as offline-first local Python+SQLite web app (stdlib) runnable on-device via Termux browser (127.0.0.1). This produces a real working app without requiring unavailable Flutter/Android SDK.

## What was built (code)
- `src/hem/` package (stdlib only): config, PBKDF2 password hashing, SQLite schema/migrations-via-init, seed, repo/service layer, HTTP UI server.
- DB schema: roles, users, departments, positions, employees, employee_history, equipment_categories, warehouses, equipment, stock_movements, stock_balances, assignments, assignment_returns, maintenance_records, stocktakes/stocktake_items (scaffold), audit_logs.
- UI pages: login/logout, dashboard, employees, departments, equipment+categories, warehouses, stock in/out/balances/movements, assignments/returns, maintenance, audit log.
- Default admin seeded only when empty DB: `admin / Admin@123` (local; must be changed by user).

## Tests (executed)
- Command: `cd ~/HEM && PYTHONPATH=src python3 -m unittest discover -s src/hem/tests -p 'test_*.py'`
- Result: `Ran 7 tests ... OK`
- Coverage: password hash/verify, DB init+seed, employee CRUD, stock in/out/balance + negative-stock guard, assignment create/return (partial/full) + over-return guard, audit log write.

## HTTP smoke (executed)
- Started server handler in-process and fetched `/login` via urllib.
- Result: HTTP 200, page contains login form.

## Assumptions / OPEN
- D-001..D-010 remain OPEN/NEED_USER_CONFIRMATION (see docs/AUDIT/05). Schema/business rules are provisional (single-device, single-warehouse default but multi-warehouse table exists, quantity-tracking default).
- No APK produced. No external network sync. No cloud.
- Not a replacement for a final Flutter/Native-Android decision; it is a working local MVP to make HEM usable now.
