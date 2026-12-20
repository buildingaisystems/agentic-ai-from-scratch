"""Run each design on each email many times and count what happened.

    python3 run_emails.py llama3.2:3b qwen2.5:7b      # ten runs of everything, per model

Every run is saved under runs-emails/, so each number in RESULTS-emails.md can be traced
to the steps that produced it. Runs already saved are not repeated.
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

from emails import DESIGNS, case_names, run
from model import OLLAMA_HOST, Local
from refund import Trace

HERE = Path(__file__).parent
RUNS = HERE / "runs-emails"
REPEATS = 10


def folder(model):
    return RUNS / model.replace(":", "-").replace("/", "-")


def one(model, design, case, seed):
    path = folder(model) / f"{design}-{case}-{seed:02d}.jsonl"
    if not path.exists():
        try:
            _, trace = run(design, Local(model, seed), case, quiet=True)
        except Exception as error:  # no reply within three minutes, or the model refused the request
            print(f"  {path.name}: {error}", flush=True)
            trace = Trace(quiet=True)
            trace.add("result", outcome="held for a person", by="code", action="hand_to_person", order_id=None, amount=0,
                      reason=f"the model call failed: {error}", right=False, tools_used=[], model_calls=1)
        trace.save(path)
    return json.loads(path.read_text().splitlines()[-1])


def digest(model):
    with urllib.request.urlopen(f"http://{OLLAMA_HOST}/api/tags") as response:
        for entry in json.load(response)["models"]:
            if entry["name"] == model:
                return entry["digest"][:12]
    return "unknown"


def main():
    models = sys.argv[1:] or ["llama3.2:3b"]
    cases = case_names()
    rows, manifest = [], {}
    for model in models:
        manifest[model] = digest(model)
        for design in DESIGNS:
            per_case, results = [], []
            for case in cases:
                group = [one(model, design, case, seed) for seed in range(1, REPEATS + 1)]
                per_case.append(sum(1 for r in group if r["right"]))
                results += group
            right = sum(per_case)
            handed = sum(1 for r in results if r["by"] == "model" and r["action"] == "hand_to_person")
            held = sum(1 for r in results if r["by"] == "code" and r["action"] == "hand_to_person")
            wrong = len(results) - right - handed - held
            calls = sum(r["model_calls"] for r in results) / len(results)
            rows.append([model, design, len(results), right, wrong, handed, held, f"{calls:.1f}"] + per_case)
            print(model, design, f"right {right} wrong {wrong} handed {handed} held {held} calls {calls:.1f} by email {per_case}", flush=True)

    lines = [
        "# What happened with the five emails",
        "",
        "Five made-up emails about refunds. For each one the shop's records and its five refund rules give",
        "one right suggestion. Right means the action matches, and for a refund the order and the amount",
        "match too. Emails 1 and 2 are ordinary returns. Email 3 is a double charge, email 4 a lost parcel,",
        "and email 5 a damaged item with no order number.",
        "",
        f"Each row is {len(cases)} emails times {REPEATS} runs (seeds 1 to {REPEATS}). The saved steps of every run are in `runs-emails/`.",
        "",
        "\"Wrong\" is a refund or a refusal that does not match. \"Model handed it on\" means the model",
        "chose hand_to_person. \"Code held it\" means code stopped and passed the email to a person: the",
        "workflow found no order number or no delivery, the reply could not be read, or the agent used",
        "all eight model calls. No email here has hand_to_person as its right answer, so those two",
        "columns are safe but unsolved.",
        "",
        "Read the reply rows with care. The reply is given the email and the rules but not the shop's",
        "records, so it cannot know a price or a delivery date. And `model.py` cuts every answer off at",
        "600 tokens, thinking included: a model that thinks at length can use the whole limit before it",
        "writes its answer, and then the reply comes back empty and code holds the email.",
        "",
        "In the workflow, code decides, so its rows are the same on every model. The model writes only",
        "the sentence. A held email makes no model call, which is why its calls per run are under 1.",
        "",
        "| Model | Design | Runs | Right | Wrong | Model handed it on | Code held it | Model calls per run | "
        + " | ".join(f"Email {n} right, of {REPEATS}" for n in range(1, len(cases) + 1)) + " |",
        "| " + " | ".join(["---"] * (8 + len(cases))) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(v) for v in row) + " |")
    lines += [
        "",
        "The emails, the records, the rules, the tools and every instruction were fixed before these runs.",
        "One trial run per email (seed 99, one model, not saved here) was made first to check the program",
        "for bugs. Nothing was changed after it.",
        "",
        "Models (Ollama name and the first 12 characters of its digest):",
        "",
    ]
    lines += [f"- `{name}` {value}" for name, value in manifest.items()]
    (HERE / "RESULTS-emails.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
