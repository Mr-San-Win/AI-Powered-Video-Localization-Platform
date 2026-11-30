# AI-Powered Video Localization Platform

**Burmese video narration, authorized custom voices, and recoverable media processing.**

A full-stack application that converts English-narrated videos into Burmese through transcription, localization, voice synthesis, synchronization, subtitles and final MP4 rendering.

**Java Spring Boot, PostgreSQL and a dedicated Python AI worker** connect transactional application services with asynchronous inference, secure ownership and checkpoint recovery. The core pipeline has completed real video-processing runs, including narration generated with my authorized custom voice.

**[Watch the real output](#real-video-demonstration) · [Hear my custom voice](#custom-ai-voice-demonstration) · [Editing gallery](#video-editing-and-customization) · [Code samples](code-samples/README.md)**

![Actual result interface playing the approved generated video](assets/screenshots/completed-video.png)

*Actual application UI with labeled demonstration API data; the preview plays an approved output from a completed processing run. Screenshot states and the UI walkthrough are separate from the real generated media below.*

## Real video demonstration

[![Play the completed Burmese-narrated video](assets/demos/custom-voice-video-poster.jpg)](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-video.mp4)

**[▶ Open/download the generated video — 6.9 seconds](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-video.mp4)**

This existing completed output contains authorized custom-voice Burmese narration, synchronized speech, visible Burmese subtitles and the background-audio mix. The published MP4 is **480 × 480, 30 fps, H.264/AAC**. It was prepared for web playback without re-encoding; the audio payload is unchanged.

Media links open the files directly; your browser may download the MP4 for playback. This is real processing output, not a slideshow or placeholder. Publication of the selected video and generated voice was explicitly approved. [Media provenance and viewing notes](assets/README.md).

## Custom AI voice demonstration

**[Listen to my generated Burmese voice — 6.08 seconds, WAV](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-preview.wav)** · [Watch it narrate the completed video](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-video.mp4)

The application uses **reference-conditioned synthesis through VoxCPM**. A user supplies an authorized recording, its exact transcript and consent attestation, then saves a private voice that can be previewed and selected for narration. This does not involve training a foundation model from scratch.

<p>
<a href="assets/screenshots/custom-voice-create.png"><img src="assets/screenshots/custom-voice-create.png" width="280" alt="Custom voice creation with a name, recording, transcript and consent"></a>
<a href="assets/screenshots/custom-voice-preview.png"><img src="assets/screenshots/custom-voice-preview.png" width="560" alt="Saved custom voice selected with the working preview player"></a>
</p>

*The forms demonstrate the actual UI with fixture account/profile data. The linked speech is my approved real generated output. Original reference recordings, reusable voice profiles and conditioning artifacts remain private.*

## Implemented feature overview

| Area | Functionality |
|---|---|
| Video localization | Timed transcription, contextual Burmese localization, narration planning and speech synchronization |
| Voice narration | Three built-in profiles; private authorized custom voices with consent, validation, preview and selection |
| Video composition | Burmese subtitles with font, size, color and position controls; watermark, blur and background-audio mixing |
| Backend services | Authenticated accounts, project management, exactly-one-video uploads and protected preview/download |
| Processing reliability | Asynchronous progress, bounded provider retries, supported same-job recovery and per-unit artifact reuse |
| Security and privacy | Ownership checks, validated media, request/resource limits and protected worker communication |

## Video editing and customization

Two configurations using the application's **actual approximate layout preview**:

<p>
<a href="assets/screenshots/composition-warm-lower.png"><img src="assets/screenshots/composition-warm-lower.png" width="300" alt="Noto Sans Myanmar, warm yellow lower-middle subtitles and top-right watermark"></a>
<a href="assets/screenshots/composition-serif-top.png"><img src="assets/screenshots/composition-serif-top.png" width="300" alt="Noto Serif Myanmar, white top subtitles, dark background box and bottom-right watermark"></a>
</p>

- **Warm lower layout:** Noto Sans Myanmar, 7% font size, warm yellow, bold, lower-middle position, watermark at 80% opacity and blur strength 2.
- **Serif top layout:** Noto Serif Myanmar, 6% font size, white text, top position with a dark background box, bottom-right watermark and blur off.

These are frontend layout previews, not newly rendered videos. Background separation and mixing run automatically; this frontend has no separate background-audio adjustment control.

| Workflow | View the actual controls |
|---|---|
| Account and project setup | [Authentication](assets/screenshots/authentication.png) · [Dashboard / project configuration](assets/screenshots/project-upload.png) · [One-video upload](assets/screenshots/video-upload.png) |
| Built-in narration | [Narrator 1](assets/screenshots/narrator-01.png) · [Narrator 2](assets/screenshots/narrator-02.png) · [Narrator 3](assets/screenshots/narrator-03.png) |
| Delivery styles | [Natural, Suspenseful, Emotional, Dramatic, Documentary](assets/screenshots/narration-styles.png) |
| Subtitle and composition settings | [Font, size, colors, position, watermark and blur](assets/screenshots/subtitle-and-branding.png) · [Mobile view](assets/screenshots/mobile-customization.png) |
| Voice workflow | [Creation and consent](assets/screenshots/custom-voice-create.png) · [Saved selection and preview](assets/screenshots/custom-voice-preview.png) |
| Processing and delivery | [Progress](assets/screenshots/processing-progress.png) · [Video preview](assets/screenshots/completed-video.png) · [Download](assets/screenshots/result-download.png) |

### Recorded frontend walkthrough

[![Watch the recorded application interactions](assets/demos/frontend-walkthrough-poster.jpg)](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/frontend-walkthrough.mp4)

**[▶ Open/download the 31-second frontend walkthrough](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/frontend-walkthrough.mp4)** — actual interactions from login through voice setup, editing, progress, playback and download. This silent screen recording uses deterministic API fixtures and the approved historical video; it is not a new live inference run. [Full gallery and capture details](assets/README.md).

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

[Architecture and service boundaries](docs/ARCHITECTURE.md)

## Technology stack

| Layer | Technology and responsibility |
|---|---|
| Frontend | HTML, CSS, JavaScript — project setup, configuration and progress |
| Application | Java 21, Spring Boot 4.1.1, Maven — APIs and domain rules |
| Persistence | PostgreSQL, Flyway — metadata and schema migrations |
| Worker | Python 3.12, FastAPI — asynchronous processing coordination |
| AI | WhisperX — transcription; Gemini — localization; VoxCPM — speech synthesis |
| Media and packaging | FFmpeg / ffprobe — processing; Docker / Compose — service packaging |

## AI processing pipeline

**Upload → audio extraction → transcription → Burmese localization → narration planning → voice synthesis → synchronization → subtitle/media composition → final MP4**

Stage and unit checkpoints protect completed work. Recovery verifies compatible inputs and artifact integrity before reuse; measured audio remains the final timing authority. [Pipeline and recovery](docs/PROCESSING_PIPELINE.md).

## Backend engineering and reliability

- **Transactional control plane:** job state, ownership and concurrent requests are managed separately from long-running inference.
- **Recoverable expensive work:** durable checkpoints and compatibility fingerprints preserve valid completed units instead of repeating inference after supported failures.
- **Bounded failure handling:** transient provider failures are classified for retry; stale attempt updates are fenced and public errors stay sanitized.
- **Duration-aware narration:** localization receives playback guidance, while actual generated audio determines fit and whether another correction is necessary.
- **Defensive media boundaries:** complete multipart validation, one-original enforcement and owner-scoped voice references protect shared processing resources.

## Selected source code samples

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

## Testing and verification evidence

| Verified evidence | Scope |
|---|---|
| Historical full regressions | **337 Java tests** and **607 Python 3.12 worker tests**, including lifecycle and recovery extensions |
| Later focused verification | **156 Java security/HTTP**, **124 worker**, **42 frontend**, **12 release-contract**, **10 deployment-contract** tests |
| Standalone public samples | **13 upload cases**, **10 progress cases**, **17 Python tests** |
| Real video processing | Completed custom-voice localization, narration, synchronization and final MP4 generation; audio/video decoding and subtitle visibility checks |
| Recovery and persistence | Controlled interruption/reuse tests and disposable database/media backup-restore verification |

These are separately recorded runs with overlapping coverage, not an aggregate test count. Automated checks, real processing and human quality review have distinct scopes. [Detailed evidence and release limitations](docs/TESTING_AND_RELIABILITY.md).

The new fixture-backed browser capture verified custom-voice selection, render-settings submission, exactly one file part, playback and download, with **zero frontend JavaScript errors**. It ran no AI inference. The published video and voice preview also pass decoding checks. [Verification scope](docs/TESTING_AND_RELIABILITY.md).

## Engineering challenges and solutions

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

The complete product source remains private. This repository contains documentation, approved visuals and selected adapted samples. The [MIT license](LICENSE) covers the documentation and sample code; the generated speech, video and media appearing in thumbnails/screenshots are **not offered under MIT**. Their publication approval is for this portfolio presentation and does not grant rights to reuse the voice or underlying media. [Sample attribution](code-samples/README.md#provenance-and-license) · [Asset rights](assets/README.md#publication-and-rights).
