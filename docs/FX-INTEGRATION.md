# FX integration milestone — personal research

## Canonical sources

The complete tracked trees of fx and unkernel already exist in vendor/. Their Git tree IDs were compared with docs/upstream-lock.tsv and matched: fx fcaba9d90d27add6efcac5cfdfdab33df0eac739, unkernel 8a7511f60a4bcf5b09633b67bf0b24d27986c8fe. Preserve upstream licenses and notices. No duplicate copy or change to vendor sources.

The original fx browser example uses AI Gateway. This integration instead uses the pinned browser SDK with createFxEngine and a custom OpenAI-compatible provider restricted to localhost Ollama. Source contract: vendor/fx/sdk/README.md, sdk/types/libfx.d.cts, sdk/browser-agent.js and the fx CI build steps. Project lead: Konstantinos Foskolakis.

## Run locally from CORSAIR

Prerequisites: reviewed Zig 0.17.1 toolchain as specified by upstream, Python 3, a JSPI-capable desktop browser, and an already-installed local Ollama model with one of the configured IDs. Do not install anything automatically or expose Ollama beyond loopback. Verify the actual model tag with ollama list. The local adapter intentionally cannot use a hosted endpoint, paid API, or API key. Model download and runtime performance are not verified.

```bash
cd /Volumes/CORSAIR/projects/europcar-local-ai
git pull --ff-only origin main
cd vendor/fx
zig build fx-core-wasm -Dwasm-surface=core -Doptimize=ReleaseSmall
cd ../..
OUT="$(python3 apps/personal-preview/stage_local.py)"
python3 -m http.server 8787 --bind 127.0.0.1 --directory "$OUT"
```

Open http://localhost:8787. Choose the installed model and enable local AI. If the browser denies CORS or JSPI, stop: do not expose the runtime to the LAN or public internet. If the model is missing, there is no automatic download. The server must already be running locally. No full resource governor exists yet. Configure CPU, context, memory and model limits in the local inference server before testing on 8 GB hardware. Browser context metadata is not a hard server RAM limit.

## Constraints / current evidence

One active turn per page, fixed endpoint and model allowlist, 400-character prompt, 512-token outgoing limit, 32 KiB request body cap, redirect refusal, no credentials or tools, 120-second abort request, engine closed per turn. Cancellation is cooperative; no guarantee that backend inference terminates or releases RAM immediately. No native OS access, no real shell, no corporate data, no model persistence or automatic cloud fallback. Multiple tabs are not globally coordinated. Local browser SDK integration is source-level only until real WASM build and Ollama/browser end-to-end testing pass. Browser CORS compatibility is pending. Hosted preview is deterministic, with local mode disabled. Local Core SQLite/IndexedDB remains a separate prototype. unkernel execution remains pending.

Run the policy unit tests: node --test apps/personal-preview/policy.test.mjs. Tests verify the endpoint and request guard, not the real engine.
