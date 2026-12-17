# HEM next-session handoff

**Snapshot:** 2026-12-17
**Assigned branch:** `animated-tribble`
**Review:** PR #1 against `main` remains OPEN; do not merge.
**Baseline before this audit:** `f198f62` (`Add personnel sorting to PWA`).

## Start here

1. Check `git status --short --branch`, `git rev-parse HEAD`, and PR #1 before editing.
2. Run `node --test tests/*.test.js`; latest recorded local result is 16/16 passed.
3. Read `docs/SOURCE_AUDIT.md`, `docs/ARCHITECTURE.md`, `docs/TRACEABILITY_MATRIX.md`, `progress/TASK_MATRIX.md`, and `progress/DECISIONS.md`.
4. Do not switch branches or import code from `master`; `main` and `master` have no common ancestor.

## Current product and evidence

- The assigned branch is a PWA. Personnel add/edit/search/sort on `name`/`position` and Service Worker behavior are locally tested.
- PWA behavior is not acceptance of the Flutter/SQLite ERP task cards.
- The source supplement contains 112 unique task cards, all archived `NOT_STARTED`. `HR-007` references missing prerequisite `ORG-005`; preserve and report this discrepancy.
- GitHub Actions remains blocked: run `50024086255` is `action_required` with zero jobs.
- `flutter`, `dart`, `adb`, `sdkmanager`, and `gradle` are absent in the current environment. Do not install tools.

## Confirmed direction and remaining gates

The owner has confirmed Flutter/Dart, native SQLite, Android phone/tablet, Windows support, offline-first, future Server–Client/LAN extensibility, and Vietnamese UI. Do not ask for those same direction decisions again.

Still OPEN: initial device/data topology; warehouse and asset tracking decisions; employee fields/status; login/RBAC/scope; approval rules; attachments/forms/reports; backup policy; build host/Termux feasibility. Do not create a business schema/migration or merge/import `master` while its relevant gate is open.

## Safe continuation

Keep the PWA regression suite intact. Before any new feature, map it to an owner instruction or source requirement and add focused tests. If the task requires Flutter, Android SDK, schema changes, or code from `master`, record the exact blocker and continue only with an independent, authorized task. Never treat `TESTED` as `APPROVED`.
