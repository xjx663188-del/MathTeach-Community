"""Compile the student and teacher editions from one exercise source."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
out = root / "build"
out.mkdir(exist_ok=True)
for version in ("student", "teacher"):
    for _ in range(2):
        result = subprocess.run(["xelatex", "-halt-on-error", "-interaction=nonstopmode",
                                 "-no-shell-escape", "-output-directory=build", f"{version}.tex"],
                                cwd=root, capture_output=True)
        if result.returncode:
            sys.stderr.buffer.write(result.stdout + result.stderr)
            sys.exit(result.returncode)
subprocess.run([sys.executable, str(root / "verify_demo.py"), str(out)], check=True)
