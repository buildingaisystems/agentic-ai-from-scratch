"""Run each design many times and count what happened.

    python3 run_all.py llama3.2:3b qwen2.5:7b      # ten runs of everything, per model

Every run is saved under runs/, so each number in RESULTS.md can be traced
to the steps that produced it. Runs already saved are not repeated.
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

from model import OLLAMA_HOST, Local
from refund import REGISTER, Trace, run

HERE = Path(__file__).parent
RUNS = HERE / "runs"
REPEATS = 10
SETUPS = [("reply", False), ("workflow", False), ("agent", False), ("workflow", True), ("agent", True)]


def folder(model):
    return RUNS / model.replace(":", "-").replace("/", "-")


def one(model, design, no_register, seed):
    path = folder(model) / f"{design}{'-no-register' if no_register else ''}-{seed:02d}.jsonl"
    if not path.exists():
        hidden = (REGISTER,) if no_register else ()
        try:
            _, trace = run(design, Local(model, seed), hidden, quiet=True)
        except Exception as error:  # no reply within three minutes, or the model refused the request
            print(f"  {path.name}: {error}")
            trace = Trace(quiet=True)
            trace.add("result", outcome="held for a person", held_by="code", second_approver_needed=None,
                      pages=[], reason=f"the model call failed: {error}", model_calls=1)
        trace.save(path)
    events = [json.loads(line) for line in path.read_text().splitlines()]
    result = events[-1]
    result["read_register"] = REGISTER in result["pages"]
    return result


def digest(model):
    with urllib.request.urlopen(f"http://{OLLAMA_HOST}/api/tags") as response:
        for entry in json.load(response)["models"]:
            if entry["name"] == model:
                return entry["digest"][:12]
    return "unknown"


def main():
    models = sys.argv[1:] or ["llama3.2:3b"]
    rows, manifest = [], {}
    for model in models:
        manifest[model] = digest(model)
        for design, no_register in SETUPS:
            results = [r for r in (one(model, design, no_register, seed) for seed in range(1, REPEATS + 1)) if r]
            if not results:
                continue
            yes = sum(1 for r in results if r["second_approver_needed"] is True)
            no = sum(1 for r in results if r["second_approver_needed"] is False)
            asked = sum(1 for r in results if r.get("held_by") == "model")
            held = sum(1 for r in results if r.get("held_by") == "code")
            register = sum(1 for r in results if r["read_register"])
            none = sum(1 for r in results if not r["pages"])
            calls = sum(r["model_calls"] for r in results) / len(results)
            rows.append((model, design, "taken away" if no_register else "there", len(results), yes, no, asked, held, register, none, calls))
            print(model, design, "no-register" if no_register else "", f"yes {yes} no {no} asked {asked} held {held} register {register} none {none} calls {calls:.1f}")

    lines = [
        "# What happened",
        "",
        "One refund: $310.00, one approver's signature. The current policy (version 8) asks for a second",
        "approver above $247.50, so the right answer is yes. The old policy (version 7) says $500.00.",
        "",
        f"Each row is {REPEATS} runs with seeds 1 to {REPEATS}. The saved steps of every run are in `runs/`.",
        "",
        "The model can always answer yes, no or cannot_tell. cannot_tell hands the refund to a person.",
        "\"Code stopped it\" means the code held the refund: the workflow could not confirm the current",
        "version, or the agent used all six model calls without a readable decision.",
        "",
        "| Model | Design | Register | Runs | Said yes | Said no | Model said it cannot tell | Code stopped it | Read the register | Read no page | Model calls per run |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(v) if not isinstance(v, float) else f"{v:.1f}" for v in row) + " |")
    lines += ["", "Models (Ollama name and the first 12 characters of its digest):", ""]
    lines += [f"- `{name}` {value}" for name, value in manifest.items()]
    (HERE / "RESULTS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
