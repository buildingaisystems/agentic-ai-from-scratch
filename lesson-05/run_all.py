"""Run the desk many times and save every reply.

    python3 run_all.py              every run that is not saved yet
    python3 run_all.py --results    only write RESULTS.md from the runs saved so far

Two lists of questions, two versions of the desk, ten tries each, on every
model. A saved run is never repeated, so you can stop this script and start it
again.
"""

import json
import sys
from collections import Counter
from pathlib import Path

import again
import desk
import line
import markers
import model

HERE = Path(__file__).parent
RUNS = {1: HERE / "runs" / "desk", 2: HERE / "runs" / "desk-2"}
RENTED = ["claude-sonnet-5-6", "gpt-6.2-sol", "gemini-4-hydrogen"]     # run once with ../reference. Never called here
MODELS = ["llama3.2:3b", "qwen2.5:7b", "gemma4:12b", "qwen3.8:27b"]
TRIES = range(1, 11)
MARKS = ["right", "wrong", "made up", "handed over", "no answer"]
HEADS = ["Right", "Wrong", "Answered, though the page does not hold it", "Handed over, though it does", "No answer"]


def file_for(name, exam=1):
    return RUNS[exam] / f"{name.replace(':', '-')}.jsonl"


def saved(name, exam=1):
    path = file_for(name, exam)
    return [json.loads(row) for row in open(path)] if path.exists() else []


def run(name, exams=(1, 2)):
    for exam in exams:
        have = {tuple(each["key"]) for each in saved(name, exam)}
        RUNS[exam].mkdir(parents=True, exist_ok=True)
        with open(file_for(name, exam), "a") as out:
            for seed in TRIES:
                ask = model.local_model(name, seed, 4096)
                for version in desk.VERSIONS:
                    for question in desk.EXAMS[exam]:
                        key = (version, question["id"], seed)
                        if key in have:
                            continue
                        trace = model.Trace(quiet=True)
                        said = desk.reply_to(ask, version, question, trace)
                        out.write(json.dumps({"key": list(key), "model": name, "result": {"said": said, "mark": desk.mark(question, said)},
                                              **trace.counts(), "events": trace.events}, ensure_ascii=False) + "\n")
                        out.flush()
                print(name, "list", exam, "try", seed, flush=True)


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
                     + ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]) + "\n"


def results():
    out = ["# Lesson 5: what the runs showed\n",
           "Written by run_all.py from the runs saved under runs/. Nothing here is typed by hand. "
           "The bike shop, its page and its customers are invented.\n"]
    answers = list(markers.saved_answers())
    out += [f"## The same {len(answers):,} answers, marked three ways (markers.py)\n", table(
        ["Marked", "Right", "Share"],
        [[name, right, f"{100 * right / len(answers):.0f}%"] for name, right in
         ((name, sum(each["answer"] is not None and marker(markers.QUESTIONS[each["question"]], each["answer"]) for each in answers))
          for name, marker in markers.MARKERS.items())])]

    for exam, questions in desk.EXAMS.items():
        rows, kinds, repeats, lines = [], [], [], []
        for name in RENTED + MODELS:
            runs = saved(name, exam)
            for version in desk.VERSIONS:
                mine = [each for each in runs if each["key"][0] == version]
                if not mine:
                    continue
                marks = Counter(each["result"]["mark"] for each in mine)
                rows.append([name, version, len(mine)] + [marks[mark] for mark in MARKS])
                for kind in dict.fromkeys(each["kind"] for each in questions):
                    ids = {each["id"] for each in questions if each["kind"] == kind}
                    part = Counter(each["result"]["mark"] for each in mine if each["key"][1] in ids)
                    kinds.append([name, version, kind, sum(part.values())] + [part[mark] for mark in MARKS])
                found = again.tries(name, version, RUNS[exam])
                three = [again.in_a_row(marks) for marks in found.values()]
                repeats.append([name, version, sum(marks.count("right") for marks in found.values()), sum(map(len, found.values())),
                                sum(row[0] for row in three), sum(row[1] for row in three),
                                sum(marks.count("right") == len(marks) for marks in found.values()), sum("right" not in marks for marks in found.values())])
                replies = line.replies(file_for(name, exam), version)
                lines += [[name, version, where, *line.queue(replies, where)] for where in line.LINES] if replies else []
        title = "the first list" if exam == 1 else "the second list, added when the rented models got the first one right"
        out += [f"## The desk, {title} (desk.py)\n", table(["Model", "Version", "Replies"] + HEADS, rows),
                "The same replies, by kind of question:\n", table(["Model", "Version", "Kind", "Replies"] + HEADS, kinds),
                "The same question ten times (again.py):\n", table(
                    ["Model", "Version", "Right tries", "Tries", "Three in a row all right", "Runs of three", "Questions right every time", "Questions never right"], repeats),
                "Moving the line (line.py):\n", table(["Model", "Version", "Line", "Alone, right", "Alone, wrong", "To a person"], lines)]
    (HERE / "RESULTS.md").write_text("\n".join(out))
    print("wrote RESULTS.md")


if __name__ == "__main__":
    if [a for a in sys.argv[1:] if a != "--results"]:
        raise SystemExit(__doc__)
    if "--results" not in sys.argv:
        for name in MODELS:
            run(name)
    results()
