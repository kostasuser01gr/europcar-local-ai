# Europcar AI — Local Core v0.1 (independent development prototype)

Not a fork or copy of lo0. No official Europcar affiliation implied. Synthetic data only. No deployment, no paid API, no external dependencies. Python 3.10+ and a modern browser. This is a separate development directory; do not overwrite existing upstream code.

## Run (macOS/Linux)

```sh
export EUROPCAR_SYNC_TOKENS="$(python3 -c 'import json,secrets; print(json.dumps({"demo":secrets.token_urlsafe(32)}))')"
python3 -c 'import os,json; print(json.loads(os.environ["EUROPCAR_SYNC_TOKENS"])["demo"])'
python3 server.py
```

Open http://127.0.0.1:8765 and enter the generated token. Keep it private. The SQLite database is local to the node; each browser profile has its own IndexedDB database and outbox keyed by token hash. Reuse the same development token across two browser profiles for the same scope. Token rotation is NOT supported. Stop server and reload previously cached UI to test offline; browser must have installed service worker. Lock is a UI state, not encryption. Clear browser storage to remove local test data. Do not enter real information.

## Run tests

`python3 -m unittest discover -s tests -v`

## Implemented

Append-only events, per-scope server SQLite, IndexedDB local storage, atomic outbox writes, retry-safe idempotent push, cursor pull, page limits, event ID collision detection, persistent tombstones, deterministic rendering, offline asset cache, basic token authentication, loopback-only host and origin checks. No external API or payment mechanism.

## Not implemented / production blockers

No model inference, fx or unkernel integration, file uploads, tool execution, official identity or RBAC, company integrations, TLS, encryption at rest, per-device identity, access revocation, key rotation, hard deletion, quota enforcement, backup/restore, distributed deployment or real browser E2E verification. Tombstones hide content but do not physically erase messages. Browser storage may be evicted; local data is not a guaranteed backup. Shared bearer token is a test credential, not corporate authentication. The server binds to loopback intentionally: multi-machine network sync requires approved TLS/identity infrastructure and production controls; do not expose this service. No promise of zero latency or RAM usage; measure on actual PCs. No synchronization of real company information until written approval and security/privacy review.
