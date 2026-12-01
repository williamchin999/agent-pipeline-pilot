"""Manual landed check: proves an update is on the remote, not just claimed.

Clones the GitHub repo fresh into a temp dir, checks out main, runs the full
test suite and the verification skill there, and prints the remote main SHA.
If this passes, the update is on GitHub main. If your local app still looks
old after this passes, your local copy is stale: pull, restart the server,
and hard refresh. Compare the SHA printed here with any build stamp the app
shows; a different stamp means you are looking at an old build.
"""
import subprocess, sys, tempfile, json
from pathlib import Path

REPO = "https://github.com/williamchin999/agent-pipeline-pilot.git"

def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)

def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        clone = run(["git", "clone", "-q", REPO, tmp + "/fresh"])
        if clone.returncode != 0:
            print("CLONE FAILED", clone.stderr); return 1
        fresh = Path(tmp) / "fresh"
        sha = run(["git", "rev-parse", "HEAD"], cwd=fresh).stdout.strip()
        print("remote main SHA:", sha)
        run([sys.executable, "-m", "venv", str(fresh / ".venv")], cwd=fresh)
        py = str(fresh / ".venv" / "bin" / "python")
        run([py, "-m", "pip", "install", "-q", "-r", "requirements.txt"], cwd=fresh)
        tests = run([py, "-m", "pytest", "-q"], cwd=fresh)
        print(tests.stdout.strip().splitlines()[-1] if tests.stdout.strip() else tests.stderr)
        verify = run([py, "-m", "tools.verify"], cwd=fresh)
        ev = json.loads((fresh / "evidence" / "verification.json").read_text())
        ok = tests.returncode == 0 and verify.returncode == 0 and ev["passed"] and ev["sha"] == sha
        print("verification evidence SHA matches remote main:", ev["sha"] == sha)
        print("LANDED CHECK:", "PASS" if ok else "FAIL")
        return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
