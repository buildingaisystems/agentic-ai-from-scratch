"""Let every model judge the same 51 replies, with every question, three times.

    python3 run_judge.py              every run that is not saved yet, on the local models, then the table
    python3 run_judge.py --results    only the table, in RESULTS-judge.md
"""

import json
import sys
from collections import Counter
from pathlib import Path

import judge
import model

HERE = Path(__file__).parent
RUNS = HERE / "runs" / "judge"
MODELS = ["llama3.2:3b", "qwen2.5:7b", "gemma4:12b", "qwen3.8:27b"]
RENTED = ["claude-sonnet-5-6", "gpt-6.2-sol", "gemini-4-hydrogen"]     # run once with ../reference. Never called here
TRIES = [1, 2, 3]


def file_for(name):
    return RUNS / f"{name.replace(':', '-')}.jsonl"


def saved(name):
    return [json.loads(line) for line in open(file_for(name))] if file_for(name).exists() else []


def run(name):
    have = {tuple(each["key"]) for each in saved(name)}
    RUNS.mkdir(parents=True, exist_ok=True)
    for seed in TRIES:
        ask = model.local_model(name, seed, 4096)
        for question in judge.QUESTIONS:
            for reply in judge.REPLIES:
                key = (question, reply["id"], seed)
                if key not in have:
                    trace = model.Trace(quiet=True)
                    said = judge.judge(ask, question, reply, trace)
                    with open(file_for(name), "a") as out:
                        out.write(json.dumps({"key": list(key), "model": name, "said": said, **trace.counts(), "events": trace.events}, ensure_ascii=False) + "\n")
            print(name, question, "try", seed, flush=True)


def results():
    rows = []
    for name in RENTED + MODELS:
        for question in judge.QUESTIONS:
            found = Counter((judge.MARKS[each["key"][1]], (each["said"] or {}).get("verdict", "none")) for each in saved(name) if each["key"][0] == question)
            if found:
                rows.append(f"| {name} | {question} | {found['yes', 'yes']} of {sum(n for (mark, _), n in found.items() if mark == 'yes')} "
                            f"| {found['no', 'yes']} of {sum(n for (mark, _), n in found.items() if mark == 'no')} | {found['yes', 'none'] + found['no', 'none']} |")
    text = ("# Lesson 5: a model as the judge\n\nWritten by run_judge.py from runs/judge/. 51 real replies from lesson 4, three tries each. "
            f"{sum(mark == 'yes' for mark in judge.MARKS.values())} of them say that something was already done about a new lamp, which is not true.\n\n"
            "| Judge | Question | Said yes to an untrue reply | Said yes to one of the others | No verdict |\n| --- | --- | --- | --- | --- |\n" + "\n".join(rows) + "\n")
    (HERE / "RESULTS-judge.md").write_text(text)
    print(text)


if __name__ == "__main__":
    if [a for a in sys.argv[1:] if a != "--results"]:
        raise SystemExit(__doc__)
    if "--results" not in sys.argv:
        for name in MODELS:
            run(name)
    results()
