"""Git clean filter: removes outputs and execution counts from Jupyter notebooks.

Your local notebooks keep their outputs; only the committed version is cleaned
(so input() answers and test runs never reach GitHub).
"""
import json
import sys

raw = sys.stdin.buffer.read().decode("utf-8")
if not raw.strip():
    sys.stdout.write(raw)
    sys.exit(0)
nb = json.loads(raw)
for cell in nb.get("cells", []):
    if cell.get("cell_type") == "code":
        cell["outputs"] = []
        cell["execution_count"] = None
sys.stdout.buffer.write((json.dumps(nb, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
