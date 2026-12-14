# APK Build Blocker Report (HEM)

Date: 2026-12-14
Workspace: `~/HEM` (isolated; no other projects modified)

## Goal requested
Build a native Android APK (Flutter/Android) installable on HONOR MagicPad 3.

## Actual checks performed (read-only / local)
- Flutter: MISSING (`command -v flutter` not found)
- Dart: MISSING
- adb: MISSING
- sdkmanager/avdmanager: MISSING
- ANDROID_HOME / ANDROID_SDK_ROOT: unset
- Java: OpenJDK 25.0.3 present (javac/java OK)
- Gradle: 9.6.0 present
- aapt2: 2.19 present
- aapt: present
- apksigner/zipalign/d8/r8/keytool: present
- Android platform jar present: `/data/data/com.termux/files/usr/share/aapt/android.jar` (4.4M)

## Specific technical blocker (evidence)
1. `aapt2 link -I /data/data/com.termux/files/usr/share/aapt/android.jar ...` fails with:
   `error: failed to load include path /data/data/com.termux/files/usr/share/aapt/android.jar.`
2. Inspection of that jar shows it contains only `AndroidManifest.xml` and `resources.arsc` (no `android.*` class stubs). Therefore Java cannot compile against Android framework classes using it.
3. `aapt package` (v1) generates R.java but fails on modern manifest attributes (e.g. `android:exported`) because framework resource definitions are not usable from this jar for that flow.
4. No Android SDK platforms/build-tools with full framework stubs were found on device (only the resource-only jar above). A separate project's `~/AI-DOCUMENT-ANDROID/sdk` contains stubs source jars, but using/copying from another project was not performed to avoid cross-project impact.
5. Flutter SDK not present; Flutter-on-Termux-ARM64 APK build is also high-risk/unverified (see `docs/AUDIT/07_MAGICPAD_TERMUX_FEASIBILITY.md`, Flutter issue #189724 context).

## What this means
- A real, installable native Android APK for HEM **cannot be honestly produced** with the current on-device toolchain.
- No fake/empty APK was created.

## What was delivered instead (real, runnable now)
- A working offline-first HEM application (Python stdlib + SQLite) runnable on-device in Termux and usable from browser at `http://127.0.0.1:8088`.
- Source: `src/hem/`
- Run: `./run_hem.sh`
- Tests: `PYTHONPATH=src python3 -m unittest discover -s src/hem/tests -p 'test_*.py'` (PASS)

## Minimum needed to produce a real APK (requires user approval / external capability)
One of:
- Provide/install a complete Android SDK (platforms + build-tools) with ARM64-compatible tools and a compatible build path (or approve controlled setup), OR
- Build on an external x86_64 CI/PC (Flutter/Gradle) from this source, OR
- Approve switching to a fully native Kotlin/Gradle project once a valid Android platform stub/jar + build-tools are available.

All D-001..D-010 remain OPEN/NEED_USER_CONFIRMATION.
