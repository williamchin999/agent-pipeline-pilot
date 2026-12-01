"""Cheap, dependency free secret and danger scan used as a hard CI gate.
CodeQL and pip audit run alongside this in the security workflow."""
import re, sys
from pathlib import Path
PATTERNS = [r"AKIA[0-9A-Z]{16}", r"gh[pousr]_[A-Za-z0-9]{20,}", r"-----BEGIN (RSA |EC )?PRIVATE KEY-----", r"(?i)(password|api_key|secret)\s*=\s*['\"][^'\"]{8,}['\"]"]
SKIP = {".git", "evidence", "__pycache__"}
hits = []
for p in Path(".").rglob("*"):
    if any(part in SKIP for part in p.parts) or not p.is_file():
        continue
    if p.suffix not in {".py", ".md", ".yml", ".yaml", ".toml", ".txt", ".json"}:
        continue
    if str(p) == "scripts/security_scan.py":
        continue
    text = p.read_text(errors="ignore")
    for pat in PATTERNS:
        for m in re.finditer(pat, text):
            hits.append(f"{p}: matched {pat[:24]}")
if hits:
    print("SECURITY SCAN FAILED"); print("\n".join(hits)); sys.exit(1)
print("security scan clean")
