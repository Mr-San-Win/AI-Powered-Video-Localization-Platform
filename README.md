# Burmese Video Localization Platform

**Burmese narration. Custom voices. Recoverable video processing.**

A full-stack AI video localization platform that turns narrated English videos into Burmese speech, subtitles and a composed MP4. **Java Spring Boot** coordinates secure, asynchronous jobs; **Python** handles AI inference and media processing. Owner-scoped access, bounded retries and checkpoint recovery support reliable long-running workflows.

**[Architecture](docs/ARCHITECTURE.md) · [Engineering decisions](docs/ENGINEERING_DECISIONS.md) · [Code samples](code-samples/README.md) · [Testing](docs/TESTING_AND_RELIABILITY.md)**

> **Portfolio showcase · Private product source**  
> An implemented application presented through architecture, selected code samples and approved screenshots. Production source remains private. [Project status](#project-status) summarizes validation and future direction.

![Burmese Video Localization Platform frontend with labeled demonstration data](assets/home.png)

[Dashboard](assets/dashboard.png) · [Project configuration](assets/configuration.png) · [Custom voices](assets/custom-voice.png) · [Progress](assets/progress.png) · [Result screen](assets/result.png) · [UI walkthrough](assets/ui-walkthrough.gif)

*Actual application screens rendered with approved demonstration data. Progress/completion states are UI fixtures, and the result contains a media placeholder. The walkthrough is a slideshow. Real processing evidence is documented separately under [Testing and reliability](#testing-and-reliability).*

## Why I built it

To make narrated content more accessible to Burmese-speaking audiences while tackling the engineering behind a real AI product: private media, long-running jobs, expensive inference and failures that should not erase completed work.

## Engineering highlights

- **Java + Python service boundaries:** transactional APIs and ownership checks stay separate from Python-native ML/media execution.
- **Recoverable processing:** eligible same-job retries and per-unit checkpoints preserve compatible completed work.
- **Compatibility before reuse:** execution fingerprints distinguish reusable artifacts from stale or incompatible outputs.
- **Timing-aware narration:** duration guidance informs localization; measured audio remains authoritative for synchronization.
- **Private media by design:** owner-scoped projects, protected results, consent-based custom voices and validated uploads.

## Implemented capabilities

| Area | What the product supports |
|---|---|
| Projects and uploads | Authenticated accounts, owner-scoped projects, exactly one original video |
| Narration | Three built-in voices; authorized custom voice creation, consent, preview and selection |
| Localization | Burmese localization, narration planning, speech generation and measured synchronization |
| Video composition | Subtitle font, size, color and position; watermark, blur and background-audio handling |
| Job lifecycle | Asynchronous progress, bounded provider retries, checkpoint recovery and protected preview/download |

## Architecture

```mermaid
flowchart TD
    UI["Browser · HTML / CSS / JavaScript"] --> API["Java Spring Boot · Control plane"]
    API <--> DB[(PostgreSQL)]
    API --> Worker["Python FastAPI · AI / media worker"]
    Worker --> AI["WhisperX · Gemini · VoxCPM"]
    Worker --> Media["FFmpeg / ffprobe"]
    API <--> Storage[(Private media and artifacts)]
    Worker <--> Storage
```

**Spring Boot** owns authentication, authorization, projects, persistence, quotas and job orchestration. **Python** runs the ML/audio/video tooling without forcing those dependencies into the Java application.

| Layer | Stack |
|---|---|
| Web and API | HTML / CSS / JavaScript · Java 21 · Spring Boot 4.1.1 · Maven |
| Data | PostgreSQL · Flyway |
| AI and media | Python 3.12 · FastAPI · WhisperX · Gemini · VoxCPM · FFmpeg |
| Packaging | Docker · Docker Compose |

**Processing:** Upload → extraction → transcription → localization → narration planning → TTS → synchronization → subtitle/media composition → MP4.

[Service boundaries](docs/ARCHITECTURE.md) · [Pipeline and recovery](docs/PROCESSING_PIPELINE.md)

## Selected code samples

Four focused **adapted, sanitized examples** with standalone tests. They demonstrate engineering decisions without publishing the production pipeline.

| Sample | Engineering focus |
|---|---|
| [Java upload contract](code-samples/java/UploadContract.java) | Complete multipart validation before side effects |
| [Java job progress](code-samples/java/JobProgress.java) | Monotonic progress, completion guards and terminal idempotency |
| [Python provider failures](code-samples/python/provider_failures.py) | Typed failure classification, bounded retry and sanitized errors |
| [Python artifact fingerprints](code-samples/python/artifact_fingerprints.py) | Deterministic compatibility keys and artifact integrity |

[Sample provenance, limitations and test command](code-samples/README.md)

## Testing and reliability

| Evidence | Verified scope |
|---|---|
| Public samples | 13 upload cases · 10 job-progress cases · 17 Python tests |
| Recorded private-project suites | 156 Java security/HTTP · 124 worker · 42 frontend · 12 release-contract · 10 deployment-contract |
| Real processing | Earlier custom-narrator runs produced a technically checked short MP4 |

Counts describe separate runs rather than an aggregate total; a later 58-test worker suite overlaps earlier coverage. Automated checks, real processing evidence and human audio/visual review are documented separately.

[Testing evidence and limitations](docs/TESTING_AND_RELIABILITY.md) · [Security model](docs/SECURITY_OVERVIEW.md)

## Engineering tradeoffs

The main challenges were preserving facts within narration windows, avoiding duplicate inference and recovering partial jobs safely. Java's transactional control plane and Python's ML ecosystem provided clear responsibilities; checkpoints and compatibility checks made expensive work recoverable.

Measured inference resource requirements and GPU infrastructure costs informed the decision not to proceed with the original hosted commercial deployment. [Engineering decisions](docs/ENGINEERING_DECISIONS.md) explains the tradeoffs.

## Project status

**Implemented private-source prototype · Pre-release showcase**

Earlier real custom-narrator runs completed video processing. Final current-version release-image/server acceptance remains incomplete, including a fresh combined acceptance of all configuration options. Public deployment and production-scale testing have not taken place.

A local-first, self-hosted open-source edition is a potential future direction, **not an implemented feature**. Security reviews describe tested controls and known limitations; the historical dependency-risk acceptance expired on **23 November 2026** and does not represent current clearance. See [testing evidence](docs/TESTING_AND_RELIABILITY.md) and [security status](docs/SECURITY_OVERVIEW.md).

## My contribution

I led product direction and engineering delivery across architecture, backend/API design, AI/media integration, reliability, security, testing and deployment preparation. I used AI-assisted development while taking responsibility for technical decisions, implementation review and validation.

## Source and license

Production source remains private. This showcase publishes reviewed documentation, approved UI images and limited adapted samples. Its [MIT license](LICENSE) covers published material, not the private product, model assets or recordings. [Asset notes](assets/README.md).
