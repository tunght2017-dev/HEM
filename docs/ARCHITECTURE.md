# HEM architecture status

**Status:** target direction `CONFIRMED` by the owner directive of 2026-12-17; detailed implementation boundaries `DESIGNED`; no ERP implementation approval is implied.

## Confirmed product direction

- Flutter/Dart.
- Native SQLite, offline-first.
- Android phones and tablets, plus Windows PC support.
- Future extensibility for Server–Client/LAN.
- Vietnamese UI.

These statements confirm the target direction, not the initial multi-device topology, sync protocol, build host, schema, user/permission model, or business workflows.

## Current source reality

The assigned `animated-tribble` branch is the PWA described in [SOURCE_AUDIT.md](SOURCE_AUDIT.md). A separate remote `master` contains Flutter/SQLite and Python sources, but the branches have no common ancestor. The remote source has not been merged, copied, built, or accepted as the active product baseline.

The current PWA remains maintained by its own tests. Its `localStorage` model is not a substitute for the confirmed SQLite target. Do not claim that PWA search, edit, or sorting proves equivalent Flutter behavior.

## Proposed software boundaries

The following layering is a **PROPOSAL** consistent with the owner directive; it is not a schema or permission decision:

1. Presentation: responsive phone/tablet/desktop views, navigation, and UI state.
2. Application: use cases and orchestration.
3. Domain: entities and approved business rules.
4. Data: repository contracts/implementations, DAOs, and mapping.
5. Infrastructure: SQLite and file storage.
6. Future Sync: explicit outbox/inbox and conflict handling only after topology and protocol decisions.
7. Future Server: authenticated API and node ownership only after the server/LAN operating model is confirmed.
8. Security and audit: policy enforcement below the UI, designed from confirmed roles/scopes and privacy requirements.

No SQL should be embedded in widgets. UI visibility is not authorization. Local writes should not be coupled to network calls.

## Gates before implementation

- The active branch must be explicitly reconciled with the separate Flutter source; no branch switching/import is authorized by this document.
- D-001 still needs the initial device/data topology; D-002/D-003 and Q-06–Q-18 still affect schema and business behavior.
- Build host and Termux feasibility are not confirmed; local Flutter/Dart/Android tools are absent.
- No migration or business schema has been created or run on this branch.
