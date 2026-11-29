# Local AI runtime — architecture and provenance

Project lead: Konstantinos Foskolakis. Repository owner: kostasuser01gr. Independent development proposal; no official Europcar endorsement.

## Reference and scope
Reference: https://lo0.web.app/ . The original site's full source, license and internal architecture have not been independently established. A direct fetch did not succeed on 2026-11-29. No mirror, copied deployment bundle, or claim to original authorship is authorized by this document.

## Existing source baseline
The pinned source tree metadata is in [upstream-lock.tsv](upstream-lock.tsv).
- `vendor/fx`: agent harness, upstream https://github.com/vercel-labs/fx, Apache-2.0. Preserve original notices; identify modifications.
- `vendor/unkernel`: WebAssembly Linux runtime, upstream https://github.com/pithings/unkernel, mixed GPL-2.0/MIT licensing; verify file-level obligations and corresponding source before distribution.
- `apps/local-core`: independent prototype with SQLite/IndexedDB event storage and loopback sync.
- `apps/presentation`: independent static design preview; not an inference runtime.
- Model weights are not committed. Select and pin candidate revision, checksum and license before distribution.

## Proposed runtime architecture (not an assertion about lo0 internals)
Browser workspace -> inference adapter -> single local reasoning/instruct worker or approved dedicated inference node.
Agent orchestration -> explicit approval and capability policy -> isolated on-demand sandbox.
Per-device local database -> durable outbox -> authenticated sync gateway -> authoritative database and versioned backups.
Knowledge retrieval -> approved local documents, indexed search, citations and deterministic validators.
Coolify -> approved internal hosts, segmented services, stateless scaling and separately engineered database consistency/recovery. No pooled RAM assumption.

## Acceptance and release gates
1. Establish license provenance for every component and asset. Obtain explicit permission or a suitable license for the original lo0 frontend before importing it.
2. Keep independent UI branding and project-lead attribution distinct from third-party copyrights. Do not remove required notices.
3. Benchmark the 0.8B/2B local model candidates on actual 8 GB Windows workstations with normal station applications; disable local inference under pressure and forbid automatic cloud fallback.
4. Test offline sync, authenticated device identities, authorization, deletion, backup/restore and network isolation.
5. Demonstrate with synthetic data only until company approval and applicable licensing/security review.
6. No paid subscription or metered provider activation. Vercel Hobby is restricted to personal/non-commercial use (https://vercel.com/docs/plans/hobby); do not deploy an enterprise proposal or operational system there without confirming eligibility. Production target is self-hosted Coolify.

No original lo0 frontend import, deployed mirror or working runtime integration is claimed.
