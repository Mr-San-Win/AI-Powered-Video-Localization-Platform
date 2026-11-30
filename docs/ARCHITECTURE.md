# Architecture

[Overview](../README.md)

This is the architecture of the implemented private application. Public hosting and a potential local-first distribution are separate from the system documented here.

```mermaid
flowchart TB
    UI["Browser frontend"] --> API["Spring Boot backend"]
    API <--> DB[("Accounts, projects, voices and jobs")]
    API --> Worker["FastAPI processing worker"]
    Worker -. "Authenticated status updates" .-> API
    API <--> Media[("Private uploads, references and results")]
    Worker <--> Media
    Worker <--> Recovery[("Retained workspace and checkpoints")]
    Worker --> Local["Transcription / synthesis / media tooling"]
    Worker --> External["Localization provider"]
```

## Responsibilities

| Component | Implemented responsibility |
|---|---|
| HTML/CSS/JavaScript frontend | Account flow, one-video project setup, narrator/style/custom-voice selection, visual settings, progress and protected results. |
| Java / Spring Boot | Authentication, ownership, upload admission, relational domain rules, quotas, job state and worker dispatch. |
| PostgreSQL / Flyway | Persisted account/project/job/voice metadata and versioned schema changes. |
| Python / FastAPI | Coordinate the selected AI/audio/video libraries through protected worker operations. |
| Media storage | Separate owner-scoped original uploads, private voice references, processing artifacts and final outputs. |
| Recovery workspace | Durable compatible stage/unit work and execution records for supported retries. |

## Why Java and Python are separate

The control plane needs explicit domain rules, transactions, locking and authorization around user-owned resources. Spring Boot and PostgreSQL suit that work.

The execution plane needs WhisperX, PyTorch, VoxCPM and audio/media libraries native to Python. Keeping them in a worker separates long-running, memory-heavy execution from ordinary API requests. It also creates responsibilities for authenticated communication, callback consistency and failure handling; the split is not free operationally.

## Asynchronous lifecycle

The user starts a persisted job and observes its status rather than keeping a web request open through inference. Supported states include queued, processing, failed and completed.

Ownership/state/concurrency guards control retry eligibility. Compatible saved work can resume through supported recovery boundaries. Stale or duplicate updates must not overwrite newer work. Some interrupted-worker cases still require operator handling; a worker becoming healthy does not prove that an old job resumed.

## Storage and privacy

Media is not an ordinary database blob. Original uploads, custom references and outputs have distinct ownership and lifecycles. Model assets are trusted operator resources, separate from user-upload namespaces.

The storage abstraction supports local persistence and private object storage. Current recovery relies on a compatible retained workspace; remote hydration, distributed leases and automatic multi-worker failover are not implemented.

## Deployment status

Docker/Compose and single-server deployment preparation exist, but final release-image/server acceptance was incomplete. The original hosted commercial deployment was deferred following inference resource profiling and evaluation of GPU infrastructure costs.

A local-first, self-hosted open-source edition is only a potential direction. No installer, local-only processing guarantee or published application source is implied. In particular, the implemented prototype uses an external localization provider.
