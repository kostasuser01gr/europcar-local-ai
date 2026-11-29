# Europcar Local AI OS

**Independent AI platform proposal for rental operations**  
**Initiator & project lead:** Konstantinos Foskolakis  
**Repository owner:** [kostasuser01gr](https://github.com/kostasuser01gr)  
**Status:** development prototype — not an official Europcar product or approved production system.

## Executive overview
A lightweight, local-first conversational AI workspace for rental stations, targeting 8 GB workstations. Proposed capabilities include local reasoning/instruction models, secure per-device databases and authorized synchronization, operations knowledge, document assistance, multilingual support, and agent tools. No mandatory external subscription or token billing is planned. The intended production infrastructure is an approved self-hosted Coolify multi-server installation using existing hardware where feasible.

## Review
- [Executive proposal and ownership statement](docs/EXECUTIVE-PROPOSAL.md)
- [Interactive static design concept](apps/presentation/index.html) — download/open locally or serve on loopback; no AI inference is connected.
- [Local Core v0.1](apps/local-core/README.md) — implemented storage/sync prototype, development-only.
- [Pinned upstream revisions](docs/upstream-lock.tsv)

## Run the design locally
From the repository root: `python3 -m http.server 8080 --bind 127.0.0.1 --directory apps/presentation` then open http://127.0.0.1:8080. No dependencies or network APIs are required for the demo. Vercel-ready static directory, but no corporate deployment is authorized; the Hobby plan is personal/non-commercial only.

## Ownership and attribution
The repository is under the personal account of the project lead. Original project design and independent implementation are attributed to Konstantinos Foskolakis, subject to applicable law and agreements. No transfer or public license of original contributions is granted by this README. Third-party sources remain under their own licenses and authorship. Imported fx and unkernel source trees retain their original notices; the original lo0 frontend is not included or claimed. Model candidate: Qwen3.5 GGUF, not committed. All third-party terms must be reviewed before distribution. Europcar marks remain with their respective owners; this is an independent proposal, not an endorsement.

## Status and controls
Local Core v0.1 implements development-only SQLite events, IndexedDB and a loopback sync API; see its README for limitations. Actual local inference, physical multi-device sync, corporate identity, encryption, RBAC, performance benchmarking and integrations are pending. Do not enter real customer or employee data. No paid services, deployment or live corporate access are authorized by this repository. Hardware/electricity/maintenance are not free. Production requires company IT, security, privacy and licensing approval.

Canonical local development: `/Volumes/CORSAIR/projects/europcar-local-ai`.

## Personal workspace preview

- [Personal Vercel demo](https://local-ai-workspace.vercel.app) — Hobby, Vercel SSO enabled; access may require sign-in. Personal non-commercial evaluation only.
- [Independent terminal-style frontend](apps/personal-preview/index.html) — source snapshot b411193ad77e78d9295b9557c1f4f646c536786e. The Vercel deployment is a static manual snapshot, not an automatically linked Git deployment.
- Hosted mode: interactive deterministic sample tasks and restricted in-memory virtual shell only. Local-only source adapter: see FX integration milestone below. No Linux, model inference, corporate systems, database synchronization or real data are connected to the hosted preview.
- No paid service or subscription was activated for the preview. Quotas and plan terms still apply. The actual station deployment remains a separate future self-hosted project subject to approval.

## Local fx integration milestone

See [FX integration](docs/FX-INTEGRATION.md) for the local WASM staging and loopback-only Ollama adapter, limitations and validation gates. The hosted preview remains a personal static demo.

Deployment verification: Vercel returned READY for `dpl_6CbPXkm3p4fAQjn2vZ5XAhW226Gz`, serving `index.html`, `policy.mjs`, and `runtime.mjs`. Project SSO remained enabled. Source snapshot: `b411193ad77e78d9295b9557c1f4f646c536786e`. Browser E2E and real WASM/model execution are not verified.
