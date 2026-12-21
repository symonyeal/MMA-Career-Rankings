"""Local gate, run by the pre-push hook in place of GitHub Actions. Exits non-zero at the first failing step."""
import subprocess
import sys

PY = sys.executable
TC = "+1.98.1"
RELEASE_OUTPUTS = ["RANKINGS.md", "README.md", "site", "*.csv", "*.json", "*.parquet"]
STEPS = [
    ["node", "--check", "site/app.js"],
    ["cargo", TC, "fmt", "--check"],
    ["cargo", TC, "clippy", "--release", "--all-targets", "--", "-D", "warnings"],
    ["cargo", TC, "test", "--release"],
    ["cargo", TC, "run", "--release", "--", "data/snapshots/2026-12-21"],
    ["git", "diff", "--exit-code", "--", *RELEASE_OUTPUTS],
    [PY, "-m", "pytest", "-q", "--basetemp=.test_tmp/gate"],
    [PY, "-m", "ruff", "check", "."],
    [PY, "-m", "pip", "check"],
]

for s in STEPS:
    print("gate:", " ".join(s), flush=True)
    if subprocess.run(s, check=False).returncode:
        sys.exit(f"gate failed: {' '.join(s)}")
print("gate passed")
