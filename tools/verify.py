"""Verification skill runner. Drives the app like a real user via its CLI,
checks results against the feature map, and writes evidence tied to the git SHA.
A claim without this artifact does not count as verified."""
import json, subprocess, sys, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def git_sha() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"

def drive(op, a, b, expected):
    out = subprocess.run([sys.executable, "-m", "app.cli", op, str(a), str(b)], cwd=ROOT, capture_output=True, text=True)
    if out.returncode != 0:
        return {"op": op, "ok": False, "error": out.stderr.strip()}
    got = json.loads(out.stdout)["result"]
    return {"op": op, "a": a, "b": b, "expected": expected, "got": got, "ok": got == expected}

def main() -> int:
    checks = [drive("add", 2, 3, 5), drive("add", -1, 1, 0), drive("subtract", 5, 3, 2)]
    # Feature checks are extended by feature PRs; see docs/FEATURE_MAP.md
    extra = ROOT / "tools" / "verify_extra.json"
    if extra.exists():
        for c in json.loads(extra.read_text()):
            checks.append(drive(c["op"], c["a"], c["b"], c["expected"]))
    evidence = {"sha": git_sha(), "checks": checks, "passed": all(c["ok"] for c in checks)}
    out_dir = ROOT / "evidence"; out_dir.mkdir(exist_ok=True)
    (out_dir / "verification.json").write_text(json.dumps(evidence, indent=2))
    print(json.dumps(evidence, indent=2))
    return 0 if evidence["passed"] else 1

if __name__ == "__main__":
    sys.exit(main())
