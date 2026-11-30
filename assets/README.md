# Application gallery and approved demonstrations

[Project overview](../README.md)

## What is real output and what is a UI capture?

| Material | What it demonstrates |
|---|---|
| [Generated custom-voice video](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-video.mp4) | Real output from the completed, recovered custom-narrator processing run: Burmese narration, synchronized speech, subtitles, background mix and final MP4. |
| [Generated custom-voice preview](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-preview.wav) | Actual 6.08-second speech generated using the owner's authorized custom voice. This is generated speech, not the reference recording. |
| [Frontend walkthrough](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/frontend-walkthrough.mp4) | A 31-second silent screen recording of actual frontend interactions with deterministic API fixtures. The result player uses the approved historical output. No new backend/AI job ran. |
| New screenshots below | Actual current HTML/CSS/JavaScript controls, meaningful selected values and illustrative account/project state. Full-screen captures carry a fixture banner; tightly framed component captures are identified here and in the README. |
| Earlier screenshots and GIF | Previously approved October captures with fixture data. The older GIF is a slideshow, not an interaction recording. |

The owner reviewed the exact generated preview and completed video locally and approved publication of **both**, confirming publication rights to the underlying footage and audio, on **30 November 2026**. The original English video was not selected for publication; no before/after source-media package is included.

## Real generated media

Media links target the public files directly, avoiding GitHub's code-file screen. A browser may download an MP4 rather than play it inline; open the saved file in a media player.

[![Play the approved generated video](demos/custom-voice-video-poster.jpg)](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/custom-voice-video.mp4)

- **Video:** 6.9 seconds; 480 × 480; 30 fps; H.264 video and stereo 48 kHz AAC audio. Approximately 1.2 MB.
- **Speech preview:** 6.08 seconds; mono 48 kHz PCM WAV. Approximately 584 KB.
- The MP4 was remuxed with web-friendly fast-start placement and metadata removal, without re-encoding. Its AAC payload matches the completed source output exactly.
- Both files pass FFmpeg decoding. The thumbnail is an extracted frame from the approved output.
- Saved run evidence establishes selected custom-voice binding, final rendering, mixed-audio/narration presence, decoding and subtitle checks. Human translation/pronunciation/voice-similarity review remains separate.

## Editing and configuration gallery

### Account, dashboard and upload

[Authentication](screenshots/authentication.png) · [Dashboard and setup](screenshots/project-upload.png) · [Selected single video](screenshots/video-upload.png)

### Three built-in narrator profiles

<p>
<a href="screenshots/narrator-01.png"><img src="screenshots/narrator-01.png" width="270" alt="Narrator 1 with Natural delivery"></a>
<a href="screenshots/narrator-02.png"><img src="screenshots/narrator-02.png" width="270" alt="Narrator 2 with Documentary delivery"></a>
<a href="screenshots/narrator-03.png"><img src="screenshots/narrator-03.png" width="270" alt="Narrator 3 with Emotional delivery"></a>
</p>

[Open the actual delivery-style menu](screenshots/narration-styles.png): Natural, Suspenseful, Emotional, Dramatic and Documentary. These images demonstrate bindings and options, not a new listening comparison.

### Authorized custom voice

[Creation, populated example fields and consent](screenshots/custom-voice-create.png) · [Saved voice selected and preview ready](screenshots/custom-voice-preview.png)

Fixture profile/account data keeps real resource identifiers private. Form inputs are illustrative; the preview audio is the approved actual generated speech. No original reference recording, reusable profile or conditioning material is included.

### Subtitle appearance, watermark and blur

[All selected settings](screenshots/subtitle-and-branding.png) · [Mobile view](screenshots/mobile-customization.png)

<p>
<a href="screenshots/composition-warm-lower.png"><img src="screenshots/composition-warm-lower.png" width="300" alt="Warm lower-middle subtitle and top-right watermark layout preview"></a>
<a href="screenshots/composition-serif-top.png"><img src="screenshots/composition-serif-top.png" width="300" alt="White top subtitle, dark background and bottom-right watermark layout preview"></a>
</p>

| Setting | Warm lower layout | Serif top layout |
|---|---|---|
| Myanmar font selection | Noto Sans Myanmar | Noto Serif Myanmar |
| Size / color | 7% / warm yellow (#ffe08a) | 6% / white (#ffffff) |
| Position | Lower Middle, centered | Top, centered |
| Contrast | Bold, outline | Bold, dark background box at 65% opacity |
| Watermark | Top right, 20% width, 80% opacity | Bottom right, 20% width, 80% opacity |
| Blur | Strength 2 | Off |

These are the application's **approximate layout previews**, with its existing gradient scene and a newly created generic portfolio watermark. They are not screenshots of newly rendered video variants. Final server rendering is separately verified in historical tests/evidence. Background separation/mixing is automatic; the current UI does not expose an independent background-audio slider.

### Progress, playback and download

[Processing progress](screenshots/processing-progress.png) · [Approved video in the result interface](screenshots/completed-video.png) · [Download action](screenshots/result-download.png)

The displayed job state is a fixture. The media itself is real historical output. The actual frontend playback and download handlers were exercised against fixture-backed responses containing that approved video.

## Recorded interaction walkthrough

[![Play the frontend interaction recording](demos/frontend-walkthrough-poster.jpg)](https://raw.githubusercontent.com/Mr-San-Win/AI-Powered-Video-Localization-Platform/main/assets/demos/frontend-walkthrough.mp4)

Recorded sequence: login → dashboard/upload selection → built-in voices/styles → custom voice form/consent → saved selection and preview → subtitle/watermark/blur settings → mobile layout → processing state → real saved-video playback → download.

This is an actual browser interaction recording, distinct from the older [screenshot slideshow](ui-walkthrough.gif). Authentication/profile creation/status responses are fixtures. No model loading, provider request or new processing job is represented. Desktop and 390px mobile capture had no frontend JavaScript errors; custom selection, render-setting payload, one-file upload and download assertions passed.

## Earlier public assets

[Home](home.png) · [Dashboard](dashboard.png) · [Configuration](configuration.png) · [Custom voice form](custom-voice.png) · [Progress](progress.png) · [Result layout](result.png) · [Screenshot slideshow](ui-walkthrough.gif)

Captured 31 October 2026 from the actual frontend with demonstration data. The old result screen uses a labeled media placeholder. They remain available as historical UI captures; the new completed-video capture above uses approved real output.

## Publication and rights

- The showcase license covers documentation and selected adapted sample code. UI screenshots are published as approved application illustrations.
- **Generated speech, video, footage-derived thumbnails and media displayed inside screenshots are not offered under the MIT license.** Their inclusion is permission for this portfolio presentation, not a grant to redistribute underlying footage, extract/reuse a speaker identity, or build a voice dataset.
- The owner's publication-rights confirmation is an attestation; this repository does not provide independent legal verification or clear unrelated third-party uses.
- Original reference recordings, reusable voice profiles, embeddings/conditioning artifacts, model assets, private source, credentials and operational logs remain excluded.
- Any additional source media, recording or future demo needs its own publication-rights/privacy review.
