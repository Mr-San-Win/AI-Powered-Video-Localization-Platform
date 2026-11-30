# Engineering decisions and tradeoffs

[Overview](../README.md)

## Transactional control plane, specialized worker

**Decision:** use Spring Boot/PostgreSQL for user-owned domain state and Python for AI/media execution.

**Reason:** ownership, job transitions and concurrent upload/process requests need a transactional boundary. Python provides the selected native inference libraries.

**Cost:** a service boundary requires protected communication, safe status updates and recovery semantics. The showcase samples demonstrate isolated principles; they are not a replacement for the application.

## Jobs instead of long HTTP requests

**Decision:** persist long-running work and expose status separately.

**Reason:** inference can exceed normal request timeouts. The user can return to a project without the browser owning computation.

**Limit:** some worker interruptions remain support-driven. Health checks alone do not prove a job is active or safely resumable.

## Reuse compatible work

**Decision:** save completed stage/unit artifacts and validate compatibility before reuse.

**Reason:** a late provider failure should not discard earlier expensive speech generation.

**Cost:** checkpoints consume storage; corrupted or changed inputs require invalidation. Shared filenames are not proof of compatibility, and owner boundaries must survive reuse.

## Use measured timing

**Decision:** provide initial localization with a duration target, use a conservative advisory estimator, then make final fit decisions from generated audio.

**Reason:** text length does not predict exact audio duration. A measured fitting correction should not trigger another correction.

**Limit:** timing pressure must not remove important source facts. Estimates cannot replace final audio checks or human review.

## Authorized voices are sensitive data

**Decision:** private, owner-scoped reusable reference profiles with explicit permission attestation.

**Reason:** custom narration is useful, but the reference may identify a person.

**Limit:** attestation is not identity verification. Retention, revocation and backups introduce operational responsibilities; automated erasure is not claimed.

## Inference resources and deployment economics

**Current product decision:** commercial cloud deployment was deferred because measured inference requirements and GPU infrastructure costs made the original hosted business model economically impractical. The core processing application had already completed real video-processing runs.

Recorded development evidence showed expensive CPU execution and limited local GPU headroom. A model-load-only check on the roughly 6 GB development GPU left about 90 MiB free; synthesis was not approved on that GPU. This supports caution about capacity, not a cloud price quote or production throughput calculation.

A real custom-voice pipeline run demonstrated completed localization and video generation, but its runtime is not directly comparable to an isolated TTS benchmark. Model load, inference, provider retries and interruption downtime need separate accounting. No measured production cost per video minute or successful larger-GPU benchmark is claimed.

A **local-first, self-hosted open-source edition is being considered, not implemented**. Hardware requirements, packaging, provider/privacy behavior and which code could be released remain design questions. The existing external localization dependency means this is not already an offline product.

## Security versus dependency compatibility

Compatible security patches were applied and actual model-loading input boundaries reviewed instead of blindly replacing tightly coupled inference dependencies. Restricted user inputs do not eliminate model supply-chain or native-library risk.

A historical private-beta dependency-risk acceptance expired on **23 November 2026**. It is not current clearance or a public-beta waiver. No dependency upgrade, renewed acceptance or security certification is claimed by this documentation refresh.

## Engineering ownership and evidence

Development was AI-assisted. Engineering ownership includes selecting requirements/tradeoffs, inspecting results, directing implementation, testing behavior and documenting limitations.

Mock tests, live control-plane checks, deterministic media replay, real inference and human review answer different questions. They are intentionally not presented as equivalent.
