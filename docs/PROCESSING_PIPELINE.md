# Processing pipeline

[Overview](../README.md)

## Implemented path

| Stage | Responsibility |
|---|---|
| Upload | Authenticate the owner, enforce one original video and validate actual media/limits. |
| Extraction | Prepare source audio without replacing the original upload. |
| Transcription | Obtain timed speech text through WhisperX. |
| Localization | Produce Burmese narration with context, factual-preservation guidance and a timing target. |
| Planning | Form narration units and their playback budgets. |
| TTS | Use the selected built-in or authorized custom voice consistently. |
| Synchronization | Evaluate measured audio and apply the existing bounded timing policy. |
| Subtitles | Produce timed Burmese text with supported visual settings. |
| Background and visual composition | Handle background sound, mix narration, and apply watermark/blur settings. |
| Render and result access | Produce a final MP4 and serve it through owner-authorized preview/download. |

```mermaid
flowchart TD
    U["Validated upload"] --> E["Extraction and transcription"]
    E --> L["Context and duration-aware localization"]
    L --> P["Narration planning"]
    P --> T["Selected-voice TTS"]
    T --> F{"Measured audio fits?"}
    F -->|Yes| S["Synchronization"]
    F -->|No, within correction budget| C["Shortening and correction"]
    C --> T
    F -->|Correction budget exhausted| X["Safe failure with retained work"]
    S --> M["Subtitles, background mix, watermark and blur"]
    M --> R["MP4 rendering"]
    R --> A["Authenticated result access"]
```

This is a high-level explanation, not a published correction algorithm or prompt specification.

## Meaning before brevity

Duration is guidance, not a deterministic promise about speech length. Factual-preservation guidance and lightweight advisories aim to prevent conciseness from removing important currencies, units, quantities or negation. They cannot establish complete semantic equivalence.

Pre-TTS duration estimates remain advisory. The actual WAV determines fit. Once a measured result can synchronize under the existing policy, the correction flow should stop rather than repeat costly inference unnecessarily.

## Voice identity

The selected voice/style stays fixed across narration units. Authorized custom voices use existing reference conditioning rather than a new training workflow. Consent is a user attestation, not biometric or legal verification. The conditioning implementation and private reference material are not published.

## Reliability and recovery

Transient provider failures are classified separately from authentication, configuration and permanent validation failures. Retry is bounded; public errors are sanitized.

Completed work is persisted at stage/unit boundaries. Reuse requires matching material inputs and an intact artifact—not just a matching filename. A later failure can preserve transcription, localization, initial TTS, correction text/audio and synchronized units where compatible.

The [public fingerprint sample](../code-samples/python/artifact_fingerprints.py) demonstrates the general idea using document conversion. It intentionally omits the production compatibility schema, media-specific inputs and orchestration.

## Boundaries

Recovery depends on retained compatible workspace and supported job state. Not every failure is retryable. This is not unlimited retry, automatic host failover or a distributed queue platform.

Background mixing, subtitles and watermark/blur are media presentation features; they do not clear copyright or voice-publication rights. Technical output verification also does not establish human translation or voice-quality acceptance.
