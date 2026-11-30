# Security and privacy overview

[Overview](../README.md)

This summarizes implemented boundaries and historical verification. It is not a certification, complete threat model or guarantee against compromise.

## Implemented controls

| Area | Approach |
|---|---|
| Authentication | Hashed passwords, validated expiring access tokens and authenticated operations. |
| Ownership | Owner-scoped project, voice, configuration, job and result access; negative cross-user tests. |
| Uploads | Complete multipart checks, one original per project, generated filenames, actual media validation and resource limits. |
| Custom voices | Permission attestation, audio preparation/validation and private references/previews. |
| Results | Authorized preview/download rather than public recording links. |
| Worker boundary | Protected service communication and guarded status/recovery handling. |
| Abuse controls | Quotas, request limiting and bounded expensive-work admission. |
| Errors | Fixed public diagnostics; private provider output and credentials are not returned to users. |

User input cannot select an arbitrary model repository, checkpoint or serialized model configuration in the reviewed path. This does not authenticate the model supply chain or prove every native operation safe.

## Current versus historical security status

Dependency and application reviews were performed in the private project. The earlier time-limited private-beta risk acceptance expired on **23 November 2026**. As of this portfolio update, it must not be read as current security clearance. This task did not renew the acceptance, upgrade the stack or perform a fresh broad audit.

Before any future release, the dependency/security decision and operational controls would need current validation. The original hosted deployment is no longer being pursued; the potential local-first edition has no implemented security model yet.

## Voice and media privacy

References and user media are sensitive, owner-scoped artifacts. Consent is attestation, not independent identity/legal verification. Some retention/deletion handling remains manual; fully automated erasure and compliance guarantees are not claimed.

Public material includes approved UI captures plus explicitly reviewed generated speech and completed video. Full-screen UI captures are labeled as fixture-backed; component captures are identified in the asset notes. The owner approved both selected generated outputs and confirmed publication rights. Original reference recordings, reusable profiles, conditioning artifacts, models, prompts, environment files, sensitive logs and deployment configuration remain excluded. Selected samples are separately adapted and scoped; see [sample provenance](../code-samples/README.md#provenance-and-license).

## Deployment controls are not deployed evidence

Prepared deployment requirements included HTTPS, private database/worker services, controlled administrative access, secret provisioning, persistence and backups. Cloudflare-based Thailand/Myanmar filtering and origin protection were intended edge controls, not features already operated publicly. Geofencing would not prevent VPN use or replace ownership checks.

No public launch, independent security certification or production-scale abuse test is claimed. Exact internal routes, tokens, operational identifiers and deployment settings are intentionally omitted.
