# Flutter Native Build Blocker (2026-12-14)

## Request
Build a fully independent Flutter Android APK (ARM64) that runs without Termux/localhost/browser.

## Facts (checked on this machine)
- Host: aarch64 (HONOR MagicPad 3 / Termux Android 17).
- No `flutter`/`dart` installed on device.
- Termux packages: no `flutter` package.
- Official Flutter release manifest (`releases_linux.json`) shows **0 stable Linux arm64 releases**.
- Flutter Linux x64 archive exists, but host is aarch64 (not runnable).
- Building Flutter APK on Linux ARM64 host is also high-risk (missing Android toolchain arm64 components per Flutter issue #189724 context noted in audit).

## What was done
- Created a Flutter project source structure in `~/HEM` (`lib/`, `pubspec.yaml`, `android/` Gradle Flutter embedding, `test/`).
- Ported core HEM business logic to Dart/SQLite (`sqflite`) for app-private DB (no Termux, no localhost).
- Added GitHub Actions workflow `.github/workflows/build-apk.yml` for x86_64 CI build (`flutter build apk --release --target-platform android-arm64`).
- Kept existing runnable Termux/local HEM app and existing signed wrapper APK as backups.

## What is NOT claimed
- No Flutter APK was built on this device.
- No claim of PASS for Flutter build/tests on this device.
- No fake APK.

## Path to real APK
Run the provided GitHub Actions workflow on x86_64 runner (or any x86_64 machine with Flutter+Android SDK), then place resulting `app-release.apk` as `~/HEM/build/HEM-Release.apk`.
