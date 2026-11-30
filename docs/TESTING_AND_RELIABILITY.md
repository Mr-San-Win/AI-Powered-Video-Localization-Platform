# Testing and reliability

[Overview](../README.md)

This separates historical private-product evidence from the independently runnable showcase examples. The private application's broad suites and AI pipeline were **not rerun** for this update. Raw reports and media remain private.

## Historical private-project runs

| Category | Recorded passing count | What it establishes |
|---|---:|---|
| Full Java regression after recovery extensions | 337 | Complete backend suite with lifecycle, ownership, fencing and recovery coverage, using a disposable migrated database. |
| Full Python 3.12 worker regression after recovery extensions | 607 | Complete current-source worker suite at that recorded checkpoint; network disabled and no model/credential mounts. |
| Java security/HTTP regression | 156 | Tested authentication, ownership, upload/storage boundaries and job/worker contracts with isolated database fixtures. |
| Python 3.12 worker regression | 124 | Mock/offline security, voice, storage, rendering, recovery, capacity and checkpoint behavior. |
| Focused worker/model-boundary regression | 58 | Includes 16 boundary cases and related adapters; overlaps other worker tests. |
| Frontend tests | 42 | API/auth flow, upload order, consent/voice/style binding, visual settings, safe errors and policy pages. |
| Release contracts | 12 | Source/build/dependency invariants, not final baked-image acceptance. |
| Deployment contracts | 10 | Configuration checks, not proof of deployment. |

**Do not sum these counts:** runs overlap and were recorded at different checkpoints. They are not coverage percentages, a current release certification or production load evidence.

## Integration and recovery checks

Recorded local browser/control-plane checks used the real frontend/backend for invited accounts, owner-scoped voice creation/selection, upload validation and visual configuration without inference.

Separate fixtures exercised retry classification, duplicate/stale updates, compatible checkpoint reuse and missing/incompatible artifact rejection. Worker-restart checks preserved fixture artifacts; database/media backup/restore checks used disposable data, including a later V11 round trip of five tables and nine checksum-verified fixture files. Three offline bundle tests covered restore safety and integrity. These were local recovery and data-integrity checks; automatic host failover and production disaster recovery were outside their scope.

## Actual video-processing acceptance

A real custom-narrator run completed transcription, Burmese localization, authorized custom-voice synthesis, synchronization, composition and final rendering. The resulting **6.9-second, 480 × 480, 30 fps H.264/AAC MP4** passed audio/video decoding and stream verification through the actual provider/TTS/media path. That run included recovery and predates later UI/security/release work.

Decoding, streams and representative subtitle visibility were checked. Separate deterministic rendering checks inspected subtitle styling, watermark and blur using saved compatible artifacts.

This is not a claim that the latest frozen website passed one fresh full browser-to-render inference run with every setting. Final release-image/server acceptance remained incomplete; commercial hosting was subsequently deferred on infrastructure economics grounds.

## Public demonstrations and new capture verification

The [asset gallery](../assets/README.md) now contains an explicitly approved historical generated video and custom-voice speech preview, alongside screenshots and a real frontend interaction recording.

- Approved video: 6.9 seconds, 480 × 480, 30 fps H.264/AAC. It decodes; a metadata/fast-start remux preserved its AAC payload exactly.
- Approved speech preview: 6.08 seconds, mono 48 kHz WAV, successfully decoded. The original reference recording remains private.
- Frontend capture: 16 actual UI screenshots and a roughly 31-second silent interaction recording. API responses are deterministic fixtures; preview/download use the approved real output.
- Capture assertions verified custom-voice selection, subtitle/render settings, one-file upload structure, playback and download; zero JavaScript page errors. A 390px layout check passed.
- Captured layout variants show the existing approximate frontend preview, not new server-rendered videos. The historical output does not demonstrate the newly selected capture settings.

These checks ran no AI inference or new backend job and do not replace fresh release acceptance. The published optimized-run clip predates later factual-preservation hardening; it is evidence of real processing, not an assertion of perfect translation. Human listening and visual review remain necessary for pronunciation, fidelity, naturalness and custom-voice similarity.

## Independently runnable public samples

The [sample runner](../code-samples/run_checks.py) compiles the adapted Java components and runs standard-library Python tests only. Its result is scoped to those adaptations. It does not exercise Spring Boot, PostgreSQL, the private worker, model behavior, authorization integration or deployment.

The sample README records the exact environment and results after the focused run. No private suites or expensive AI work are needed.

## Known limits

- No public-user scale, sustained load, production uptime or measured production cost claim.
- Existing recovery needs retained compatible workspace; distributed leases/hydration are not implemented.
- Interrupted work can require operator handling.
- Final immutable release images and fresh current-version server E2E were not accepted.
- Historical dependency-risk acceptance has expired; this is not current security clearance.
- The possible local-first edition has no implementation/test evidence.

The evidence distinguishes completed application engineering from the separate requirements of a deployed release.
