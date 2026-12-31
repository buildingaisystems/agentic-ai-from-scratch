"""Reads a saved run aloud: every prompt that was sent, and the reply. No model needed.

    python3 read_run.py                               the list of runs
    python3 read_run.py runs/chair/gemini-big-4.json
"""
import json, sys
from pathlib import Path

if len(sys.argv) < 2:
    for file in sorted(Path("runs").rglob("*.json")):
        print(file)
else:
    run = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(run["model"])
    for number, (prompt, reply) in enumerate(run["calls"], 1):
        print(f"\n{'=' * 24} call {number}, what was sent\n{prompt}\n{'-' * 24} what came back\n{reply}")
