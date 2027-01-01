#!/usr/bin/env python3
"""Check exactly the staged tree, including partially staged post/image edits."""
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
cache = (root / ".cache").resolve()
if not cache.is_relative_to(root):
    raise SystemExit("Refusing a staged-check directory outside the project")
cache.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(prefix="staged-flags-", dir=cache) as name:
    staged = Path(name)
    subprocess.run(["git", "checkout-index", "--all", f"--prefix={staged}/"],
                   cwd=root, check=True)
    checker = staged / "tools/flag_redaction.py"
    if not checker.is_file():
        raise SystemExit("Stage the mandatory flag checker before committing")
    result = subprocess.run([sys.executable, str(checker), "--check"], cwd=staged)
    if result.returncode:
        raise SystemExit("Commit blocked: redact flags and stage the reviewed files and manifest")
