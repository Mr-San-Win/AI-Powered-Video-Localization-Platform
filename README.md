# AI-Powered Video Localization Platform

**AI-powered video localization, custom voice synthesis, and recoverable media processing.**

A full-stack application that converts English-narrated videos into Burmese through transcription, language localization, voice synthesis, synchronization, subtitles and final video rendering.

**Java Spring Boot, PostgreSQL and a dedicated Python AI worker** combine transactional backend services with asynchronous inference, secure resource ownership and checkpoint-based recovery. The core pipeline has successfully generated Burmese-narrated videos, including authorized custom voice narration.

This showcase contains architecture documentation, selected implementation examples, verification evidence and approved application screenshots. The complete product source remains private.

**[Architecture](docs/ARCHITECTURE.md) · [Pipeline](docs/PROCESSING_PIPELINE.md) · [Code samples](code-samples/README.md) · [Testing](docs/TESTING_AND_RELIABILITY.md)**

## Application preview

![Application dashboard and narrator selection, rendered with demonstration data](assets/dashboard.png)

[Home](assets/home.png) · [Project setup and composition settings](assets/configuration.png) · [Custom voices](assets/custom-voice.png) · [Processing progress](assets/progress.png) · [Result interface](assets/result.png) · [Walkthrough](assets/ui-walkthrough.gif)

<details>
<summary>Explore custom voice and result screens</summary>

![Custom voice form without private recordings or transcripts](assets/custom-voice.png)

![Result interface with an explicitly labeled media placeholder](assets/result.png)

</details>

*Actual frontend screens rendered with approved demonstration data; progress/completion states are UI fixtures and the result uses a media placeholder. The walkthrough is a screenshot slideshow. Real processing evidence is documented separately under [Testing and reliability](#testing-and-reliability).*

## Implemented capabilities

| Area | Functionality |
|---|---|
| Video localization | Timed transcription, contextual Burmese localization, narration planning and speech synchronization |
| Voice narration | Three built-in profiles; private authorized custom voices with consent, validation, preview and selection |
| Video composition | Burmese subtitles with font, size, color and position controls; watermark, blur and background-audio mixing |
| Backend services | Authenticated accounts, project management, exactly-one-video uploads and protected preview/download |
| Processing reliability | Asynchronous progress, bounded provider retries, supported same-job recovery and per-unit artifact reuse |
| Security and privacy | Ownership checks, validated media, request/resource limits and protected worker communication |

## Engineering highlights

- **Transactional control plane:** job state, ownership and concurrent requests are managed separately from long-running inference.
- **Recoverable expensive work:** durable checkpoints and compatibility fingerprints preserve valid completed units instead of repeating inference after supported failures.
- **Bounded failure handling:** transient provider failures are classified for retry; stale attempt updates are fenced and public errors stay sanitized.
- **Duration-aware narration:** localization receives playback guidance, while actual generated audio determines fit and whether another correction is necessary.
- **Defensive media boundaries:** complete multipart validation, one-original enforcement and owner-scoped voice references protect shared processing resources.

## System architecture

```mermaid
flowchart TD
    Browser["Browser · HTML / CSS / JavaScript"] --> API["Spring Boot · Application and job control"]
    API <--> DB[("PostgreSQL · Domain state")]
    API -->|Dispatch| Worker["FastAPI · AI and media execution"]
    Worker -.->|Status updates| API
    API <--> Storage[("Private media and artifacts")]
    Worker <--> Storage
    Worker --> Models["WhisperX / VoxCPM · Local inference"]
    Worker --> Provider["Gemini · External localization provider"]
    Worker --> Media["FFmpeg / ffprobe · Media processing"]
```

**Java** handles authentication, authorization, persistence, quotas, REST contracts and transactional job orchestration. **Python** handles inference and media processing through its native model/tooling ecosystem. The worker boundary keeps lengthy computation outside ordinary API request lifetimes.

| Layer | Technology and responsibility |
|---|---|
| Frontend | HTML, CSS, JavaScript — project setup, configuration and progress |
| Application | Java 21, Spring Boot 4.1.1, Maven — APIs and domain rules |
| Persistence | PostgreSQL, Flyway — metadata and schema migrations |
| Worker | Python 3.12, FastAPI — asynchronous processing coordination |
| AI | WhisperX — transcription; Gemini — localization; VoxCPM — speech synthesis |
| Media and packaging | FFmpeg / ffprobe — processing; Docker / Compose — service packaging |

[Architecture and service boundaries](docs/ARCHITECTURE.md)

## Processing pipeline

**Upload → audio extraction → transcription → Burmese localization → narration planning → voice synthesis → synchronization → subtitle/media composition → final MP4**

Stage and unit checkpoints protect completed work. Recovery verifies compatible inputs and artifact integrity before reuse; measured audio remains the final timing authority. [Pipeline and recovery](docs/PROCESSING_PIPELINE.md).

## Selected code samples

Four focused **adapted, sanitized examples**, with standalone tests and documented production boundaries:

| Sample | Problem demonstrated |
|---|---|
| [Java upload contract](code-samples/java/UploadContract.java) | Validate every multipart part before storage or other side effects |
| [Java job progress](code-samples/java/JobProgress.java) | Enforce progress invariants, completion prerequisites and terminal idempotency |
| [Python provider failures](code-samples/python/provider_failures.py) | Classify failures, bound retries and preserve causes behind safe outward errors |
| [Python artifact fingerprints](code-samples/python/artifact_fingerprints.py) | Derive deterministic compatibility keys and verify output integrity |

Run the examples with JDK 21+ and Python 3.11+:

```bash
python3 code-samples/run_checks.py
```

[Tests, provenance and adaptation scope](code-samples/README.md)

## Testing and reliability

| Verified evidence | Scope |
|---|---|
| Historical full regressions | **337 Java tests** and **607 Python 3.12 worker tests**, including lifecycle and recovery extensions |
| Later focused verification | **156 Java security/HTTP**, **124 worker**, **42 frontend**, **12 release-contract**, **10 deployment-contract** tests |
| Standalone public samples | **13 upload cases**, **10 progress cases**, **17 Python tests** |
| Real video processing | Completed custom-voice localization, narration, synchronization and final MP4 generation; audio/video decoding and subtitle visibility checks |
| Recovery and persistence | Controlled interruption/reuse tests and disposable database/media backup-restore verification |

These are separately recorded runs with overlapping coverage, not an aggregate test count. Automated checks, real processing and human quality review have distinct scopes. [Detailed evidence and release limitations](docs/TESTING_AND_RELIABILITY.md).

## Engineering tradeoffs

- **Meaning versus timing:** concise localization needs factual-preservation guidance; measured audio checks avoid treating text estimates as guarantees.
- **Latency versus repeated work:** provider retries and durable unit checkpoints preserve completed inference across supported recovery paths.
- **Inference versus application resources:** profiling separated model load, synthesis and provider time, informing the cloud deployment decision rather than assuming web-server capacity covers ML workloads.

[Engineering decisions](docs/ENGINEERING_DECISIONS.md) · [Security and privacy](docs/SECURITY_OVERVIEW.md)

## Project status

The core application is implemented, with successful real processing runs and automated verification across backend, worker, frontend, security and recovery components.

Commercial cloud deployment was deferred because measured inference requirements and GPU infrastructure costs made the original hosted business model economically impractical. This was an infrastructure economics decision; the implemented core remains functional.

Public deployment, production-scale validation and final current-version release/server acceptance were not completed. A local-first, self-hosted edition is a possible future direction, **not an implemented feature**. Detailed validation and historical dependency-review limitations remain in the linked technical documentation.

## My contribution

I led product and system design, backend architecture and REST APIs, persistence, AI/media integration, asynchronous orchestration, recovery, security and validation. I also evaluated resource requirements and deployment tradeoffs. AI-assisted development supported implementation; I owned the engineering decisions, review and verification.

## Source and license

The complete product source remains private. This repository publishes reviewed documentation, approved screenshots and selected adapted examples. The [MIT license](LICENSE) covers the material published here; it does not grant rights to the absent private product, model assets or recordings. [Sample attribution](code-samples/README.md#provenance-and-license) · [Asset notes](assets/README.md).
