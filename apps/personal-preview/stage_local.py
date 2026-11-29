"""Build the local browser preview from reviewed, pinned repo files.
No installs, downloads, model pulls, hosting or subprocess builds are performed here.
"""
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
FX = ROOT / "vendor" / "fx"
WASM = FX / "zig-out" / "bin" / "fx-core.wasm"
EXPECTED_TREE = "fcaba9d90d27add6efcac5cfdfdab33df0eac739"
actual = subprocess.check_output(["git", "rev-parse", "HEAD:vendor/fx"], cwd=ROOT, text=True).strip()
if actual != EXPECTED_TREE:
    raise SystemExit("Pinned fx tree changed: review before staging.")
if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "vendor/fx"], cwd=ROOT).returncode:
    raise SystemExit("Tracked upstream changes: review first.")
if not WASM.is_file():
    raise SystemExit("Build fx-core.wasm first (see README).")
with WASM.open("rb") as f:
    if f.read(8) != b"\x00asm\x01\x00\x00\x00":
        raise SystemExit("Invalid WASM header.")
out = Path(tempfile.mkdtemp(prefix="local-preview-", dir=ROOT / "apps" / "personal-preview"))
for name in ("index.html", "policy.mjs", "runtime.mjs"):
    shutil.copy2(ROOT / "apps" / "personal-preview" / name, out / name)
sdk = FX / "sdk"
for src in sdk.rglob("*"):
    rel = src.relative_to(sdk)
    if any(p in {"tests", "scripts", "node_modules", "tools", "node", ".git"} for p in rel.parts):
        continue
    if src.is_file() and not src.is_symlink() and src.suffix in {".js", ".mjs"}:
        dest = out / "sdk" / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
shutil.copy2(WASM, out / "sdk" / "fx-core.wasm")
for name in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
    shutil.copy2(FX / name, out / "sdk" / name)
print(out)
