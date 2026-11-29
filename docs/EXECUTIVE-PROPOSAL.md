# Executive proposal — Local AI for rental operations

**Initiator and project lead:** Konstantinos Foskolakis  
**Repository owner:** kostasuser01gr  
**Status:** independent development proposal; not approved for production.  
**Canonical development path:** /Volumes/CORSAIR/projects/europcar-local-ai

## Objective
Develop a local-first AI workspace inspired by modern conversational assistants, tailored to rental station workflows, multilingual customer service, approved procedures, fleet coordination and document assistance. Target 8 GB workstations without compromising existing operational software.

## Ownership and provenance
The GitHub repository is controlled by its personal account owner. Project leadership and independent application contributions are attributed to Konstantinos Foskolakis; legal title to original contributions is subject to applicable law, employment/IP agreements and third-party rights. No rights are transferred to a company or external party by this proposal. Any company license, handover, commercial deployment or contribution arrangement requires a separately agreed written instrument. No claim is made to ownership of Europcar marks, lo0, fx, unkernel or third-party models. Keep all existing copyright notices, licenses, and upstream lock entries; comply with redistribution/source obligations before distribution. Original application code is not offered under a public license by this document.

## Architecture target
- Thin browser workspace with per-user local storage; native SQLite where approved. Offline queue and authenticated synchronization, per-record authorization, conflict handling and deletion propagation.
- One active quantized local inference worker per workstation, adaptive admission control, CPU and memory budgets; heavier reasoning optionally delegated to approved dedicated nodes. Compare Qwen 0.8B/2B candidates using measured Greek/English task quality and system responsiveness. No model runtime integrated yet.
- Self-hosted Coolify control plane on approved Linux server(s); separately managed worker nodes, registry, internal reverse proxy and network segmentation. Scale stateless components independently; do not share raw SQLite files across servers. Use a single authoritative sync datastore initially; separately evaluate replicated database or failover with backup/restore and consistency guarantees. Coolify does not automatically pool RAM or make stateful services highly available.
- Security: corporate IT-approved identity, per-device registration, RBAC, TLS, encryption at rest, audit, retention, access revocation, least privilege and human approval for consequential writes. No corporate data before written authorization.
- Model adaptation: approved synthetic or properly governed datasets, versioned prompts/RAG/LoRA, regression evaluation and rollback. No automatic training on staff/customer chats.

## Cost policy
No paid subscriptions, external token charges, metered APIs or cloud services as mandatory dependencies. Use existing authorized hardware where feasible. Electricity, storage, maintenance, replacements and staff time are real costs; zero total cost cannot be promised. No Vercel Hobby corporate deployment: personal/non-commercial restrictions apply. The static demo is portable, Vercel-ready, and runs without a build or remote dependencies; publish only after applicable plan/terms and scope are confirmed. Production target is self-hosted Coolify.

## Development gates
1. Local core: verify code, sync replay and test results; browser end-to-end.
2. Runtime: local inference, bounded reasoning, measure peak RAM/CPU/latency and existing software responsiveness on actual 8 GB Windows workstations.
3. UX: conversations, history, projects, document workspace, local search and knowledge.
4. Sync: authenticated multi-device LAN tests, offline recovery, authorization isolation, retention/deletion, backup and restore.
5. Agent tools: sandbox, allowlists, read-only integrations first; explicit approval for writes.
6. Pilot: synthetic data, IT/security/privacy review, measured acceptance criteria, rollback plan.
7. Production: written company authorization, legal/licensing review, approved infrastructure, support and operational ownership agreement.

## Current evidence
Upstream fx and unkernel source trees are recorded in docs/upstream-lock.tsv. Local Core v0.1 is present in apps/local-core; its README lists implemented features and blockers. The static design in apps/presentation is interactive but has no inference, database, network API or production integration. No live corporate deployment or new paid subscription has been activated.

References: https://coolify.io/docs/core/infrastructure/scaling/multi-server-deployments ; https://vercel.com/docs/plans/hobby ; upstream provenance: docs/upstream-lock.tsv.
