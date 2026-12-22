"""Run the agent many times and count what happened.

    python3 run_all.py llama3.2:3b qwen2.5:7b     ten runs of each setup, per model

One run is a story, not a result. Every run is saved under runs/, so each
number in RESULTS.md can be traced to the steps that produced it. Runs
already saved are not repeated.
"""

import json
import statistics
import sys
import urllib.request
from pathlib import Path

import agent

HERE = Path(__file__).parent
RUNS = HERE / "runs"
REPEATS = 10
SETUPS = ["off", "read", "seen"]   # when is a decision accepted? See agent.py.
CURRENT = "refund-policy-v8.md"


def server(path):
    with urllib.request.urlopen(f"http://{agent.HOST}{path}") as response:
        return json.load(response)


def one(model, guard, seed):
    path = RUNS / model.replace(":", "-").replace("/", "-") / f"guard-{guard}-{seed:02d}.jsonl"
    if not path.exists():
        try:
            _, trace = agent.run(agent.local_model(model, seed), quiet=True, guard=guard)
        except Exception as error:  # no reply within three minutes, or the model refused the request
            print(f"  {path.name}: {error}")
            trace = agent.Trace(quiet=True)
            trace.add("result", outcome="held for a person", held_by="code", pages=[],
                      reason=f"the model call failed: {error}", model_calls=1, tokens_in=0, tokens_out=0, seconds=0)
        trace.save(path)
    return json.loads(path.read_text().splitlines()[-1])


def main():
    models = sys.argv[1:] or ["llama3.2:3b"]
    digests = {entry["name"]: entry["digest"][:12] for entry in server("/api/tags")["models"]}
    rows = []
    for model in models:
        for guard in SETUPS:
            results = [one(model, guard, seed) for seed in range(1, REPEATS + 1)]
            decided = [r for r in results if r["outcome"] == "decided"]
            rows.append([
                model, guard, len(results),
                sum(1 for r in decided if r["second_approver_needed"]),
                sum(1 for r in decided if not r["second_approver_needed"]),
                sum(1 for r in results if r.get("held_by") == "model"),
                sum(1 for r in results if r.get("held_by") == "code"),
                sum(1 for r in results if not r["pages"]),
                sum(1 for r in results if CURRENT in r["pages"]),
                f"{statistics.mean(r['model_calls'] for r in results):.1f}",
                f"{statistics.mean(r['tokens_in'] for r in results):.0f}",
                f"{statistics.mean(r['tokens_out'] for r in results):.0f}",
                f"{statistics.median(r['seconds'] for r in results):.1f}",
            ])
            print(*rows[-1])

    head = ["Model", "Guard", "Runs", "Said yes", "Said no", "Model said it cannot tell", "Code stopped it",
            "Read no page", "Read the current policy", "Model calls per run", "Tokens in per run",
            "Tokens out per run", "Seconds per run (middle run)"]
    lines = ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"]
    lines += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    lines += ["", "Models (the runner's name and the first 12 characters of its digest), "
              f"runner version {server('/api/version')['version']}:", ""]
    lines += [f"- `{model}` {digests.get(model, 'unknown')}" for model in models]
    (HERE / "RESULTS-table.md").write_text("\n".join(lines) + "\n")
    print("wrote RESULTS-table.md")


if __name__ == "__main__":
    main()
