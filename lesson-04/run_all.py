"""Run every experiment of this lesson many times, and count what happened.

    python3 run_all.py              every run that is not saved yet, then RESULTS.md
    python3 run_all.py --results    only write RESULTS.md from the runs saved so far

One run is a story, not a result. Every run is saved under runs/ with every
step, so each number in RESULTS.md can be traced to the steps behind it. A
saved run is never repeated, so you can stop this script and start it again.
"""

import json
import sys
import time
from collections import Counter
from pathlib import Path

import forty_tools
import hotel
import model
import notebook
import office_move
import recall
import tidy
import two_days
import warehouse

HERE = Path(__file__).parent
RUNS = HERE / "runs"
MODELS = ["llama3.2:3b", "qwen2.5:7b", "gemma4:12b", "qwen3.8:27b"]
RENTED = ["claude-sonnet-5-6", "gpt-6.2-sol", "gemini-4-hydrogen"]     # run once with ../reference/run_rented.py. Never called here
SEEDS = [1, 2, 3]
PARTS = ["two-days", "warehouse", "office-move", "forty-tools", "recall", "tidy"]


def file_for(part, name):
    return RUNS / part / (name.replace(":", "-") + ".jsonl")


def saved(part, name):
    path = file_for(part, name)
    return [json.loads(line) for line in open(path)] if path.exists() else []


class Book:
    """The saved runs of one part and one model. A run that is in it is not run again."""

    def __init__(self, part, name):
        self.part, self.name = part, name
        self.have = {tuple(run["key"]) for run in saved(part, name)}

    def run(self, key, work):
        """work takes a trace and returns the result of the run, as a dictionary."""
        if tuple(key) in self.have:
            return
        trace, started = model.Trace(quiet=True), time.time()
        result = work(trace)
        record = {"key": list(key), "model": self.name, "result": result, **trace.counts(),
                  "seconds": round(time.time() - started, 1), "events": trace.events}
        path = file_for(self.part, self.name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a") as out:
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
        self.have.add(tuple(key))
        print(self.part, self.name, *key, json.dumps(result, ensure_ascii=False)[:110], flush=True)


# ---------------------------------------------------------------- the parts

def run_two_days(name):
    book = Book("two-days", name)
    for seed in SEEDS:
        ask = model.local_model(name, seed, 8192)
        for way in two_days.WAYS:
            def work(trace):
                monday, notes, tuesday = two_days.two_days(ask, way, trace)
                return {"monday": monday, "notes": notes, "tuesday": tuesday,
                        "knows": two_days.knows(tuesday), "news": two_days.has_the_news(tuesday)}
            book.run((way, seed), work)


def run_warehouse(name):
    book = Book("warehouse", name)
    for seed in SEEDS:
        ask = model.local_model(name, seed, 4096)
        for shelf in warehouse.SHELVES:
            for arm in warehouse.ARMS:
                def work(trace):
                    said, opened = warehouse.pick(ask, arm, shelf, trace)
                    return {"said": said, "opened": opened, "mark": warehouse.mark(shelf, said)}
                book.run((arm, shelf[0], seed), work)


def run_office_move(name):
    book = Book("office-move", name)
    for seed in SEEDS:
        ask = model.local_model(name, seed, 16384)
        for arm in office_move.ARMS:
            def work(trace):
                done, finished = office_move.start_again(ask, arm, trace)
                return {"order_book": done, "finished": finished, **office_move.count(done)}
            book.run((arm, seed), work)


def run_forty_tools(name):
    book = Book("forty-tools", name)
    for seed in SEEDS:
        ask = model.local_model(name, seed, 16384)
        for way in forty_tools.WAYS:
            for request, wanted in forty_tools.REQUESTS:
                def work(trace):
                    picked, found = forty_tools.choose(ask, way, request, trace)
                    return {"picked": picked, "wanted": wanted, "right": picked == wanted, "was_there": wanted in found}
                book.run((way, wanted, seed), work)


def notebook_file(name, count, seed):
    return RUNS / f"notebook-{count}" / f"{name.replace(':', '-')}-{seed}.jsonl"


def run_recall(name):
    book = Book("recall", name)
    for count in [0] + hotel.SIZES:
        for seed in SEEDS:
            later = model.local_model(name, seed, recall.NUM_CTX)
            kept = {"everything" if count else "nothing": hotel.written(count) if count else ""}
            if count:
                path = notebook_file(name, count, seed)
                if not path.exists():
                    trace = model.Trace(quiet=True)
                    notebook.keep(model.local_model(name, seed, notebook.NUM_CTX), count, trace)
                    trace.save(path)
                    print("notebook", name, count, seed, len(tidy.last_notebook(path)), "notes", flush=True)
                kept["notebook"] = "\n".join(tidy.last_notebook(path))
            for way, text in kept.items():
                for question in hotel.QUESTIONS:
                    def work(trace):
                        answer = recall.ask_later(later, text, question, trace)
                        return {"answer": answer, "mark": recall.mark(question, answer)}
                    book.run((way, count, question["id"], seed), work)


def run_tidy(name):
    book = Book("tidy", name)
    for seed in SEEDS:
        ask = model.local_model(name, seed, notebook.NUM_CTX)
        before = tidy.last_notebook(notebook_file(name, 100, seed))
        for way in tidy.WAYS:
            def work(trace):
                notes = tidy.tidy(ask, way, before, trace)
                answers = {}
                for question in hotel.QUESTIONS:
                    answer = recall.ask_later(ask, "\n".join(notes), question, trace)
                    answers[question["id"]] = [recall.mark(question, answer), answer]
                return {"before": len(before), "after": len(notes), "notes": notes, "answers": answers}
            book.run((way, seed), work)


WORK = {"two-days": run_two_days, "warehouse": run_warehouse, "office-move": run_office_move,
        "forty-tools": run_forty_tools, "recall": run_recall, "tidy": run_tidy}


# ---------------------------------------------------------------- the results

def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
                     + ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]) + "\n"


def mark_again(run):
    """The mark of a saved answer, made now. The marker was corrected after the first count, so the saved mark can be out of date."""
    return recall.mark({each["id"]: each for each in hotel.QUESTIONS}[run["key"][2]], run["result"]["answer"])


def asked_back(run):
    """The right tool was in front of it, and it asked the person something instead of using it. Not a miss: some requests leave out a date or a name."""
    last = [event["reply"]["message"].get("content") or "" for event in run["events"] if event["kind"] == "model_reply"][-1]
    return run["result"]["picked"] is None and run["result"]["was_there"] and "?" in last


def right_after_tidying(run):
    questions = {each["id"]: each for each in hotel.QUESTIONS}
    return sum(recall.mark(questions[name], answer) == "right" for name, (_, answer) in run["result"]["answers"].items())


def mean(runs, field):
    return f"{sum(run[field] for run in runs) / len(runs):,.0f}" if runs else ""


def groups(part, places=(0,)):
    """The runs of a part, by model and by the parts of the key that matter."""
    for name in RENTED + MODELS:
        found = {}
        for run in saved(part, name):
            found.setdefault(tuple(run["key"][place] for place in places), []).append(run)
        yield from ((name, key, runs) for key, runs in found.items())


def results():
    out = ["# Lesson 4: what the runs showed\n",
           "Written by run_all.py from the runs saved under runs/. Nothing here is typed by hand. "
           f"The names with a colon are models on one computer, seeds {', '.join(map(str, SEEDS))}. The other three are rented by the "
           "token, three tries each, with how hard they think left at each company's default.\n",
           "Tokens are what each model's own server counted. Every maker counts in its own way, so compare tokens within a model, never between two.\n",
           "Changed after the first count, and said here so you can judge it: the marker for the promise to Elena Rossi only knew the word "
           "\"free\", and now also knows \"complimentary\" (every saved answer was marked again); the arm \"tool checks\" and the tables "
           "\"A real desk\" and \"Somebody else's notebook\" were added; "
           "so was the column \"Had it, and asked something back\", because a model that asks for a missing date is not wrong.\n",
           "The hotel, the shop, the warehouse, the office and everyone in them are invented.\n"]

    out += ["## Two days (two_days.py)\n", table(
        ["Model", "Kept", "Runs", "On Tuesday it knows what it is about", "It has the real news"],
        [[name, key[0], len(runs), sum(run["result"]["knows"] for run in runs), sum(run["result"]["news"] for run in runs)] for name, key, runs in groups("two-days")])]

    rows = []
    for name, (way, count), runs in groups("recall", (0, 1)):
        marks = Counter(map(mark_again, runs))
        rows.append([name, way, count, len(runs), marks["right"], marks["old"], marks["not known"], marks["made up"], marks["wrong"],
                     mean(runs, "tokens_in"), sum(run["prompts_cut"] for run in runs)])
    out += ["## Ten questions about the guests (recall.py, notebook.py)\n", table(
        ["Model", "Kept", "Days", "Answers", "Right", "Old answer", "Not known", "Made up", "Wrong", "Tokens read per question", "Prompts cut"], rows)]

    rows = []
    for name in RENTED + MODELS:
        for count in hotel.SIZES:
            for seed in SEEDS:
                path = notebook_file(name, count, seed)
                if path.exists():
                    events = [json.loads(line) for line in open(path)]
                    replies = [event["reply"] for event in events if event["kind"] == "model_reply"]
                    use = Counter(event["tool"] for event in events if event["kind"] == "tool_result" and event["ran"])
                    notes = tidy.last_notebook(path)
                    rows.append([name, count, seed, use["add_note"], use["cross_out"], len(notes), sum(map(len, notes)), len(replies),
                                 f"{sum(reply.get('prompt_eval_count') or 0 for reply in replies):,}"])
    out += ["What keeping each notebook took:\n", table(
        ["Model", "Days", "Seed", "Notes added", "Crossed out", "Notes at the end", "Characters at the end", "Model calls", "Tokens read"], rows)]

    rows = []
    for name in RENTED + MODELS:
        runs = [run for run in saved("recall", name) if run["key"][0] != "nothing"]
        for question in hotel.QUESTIONS:
            row = [name, question["id"], question["kind"]]
            for way in ("everything", "notebook"):
                for count in hotel.SIZES:
                    marks = Counter(mark_again(run) for run in runs if run["key"][:3] == [way, count, question["id"]])
                    row.append(", ".join(f"{number} {mark}" for mark, number in marks.most_common()))
            rows.append(row)
    out += ["The same answers, question by question:\n", table(
        ["Model", "Question", "Kind"] + [f"{way}, {count} days" for way in ("everything", "notebook") for count in hotel.SIZES], rows)]

    rows = []
    for name, (way,), runs in groups("tidy"):
        for run in runs:
            before = [mark_again(each) for each in saved("recall", name) if each["key"][:2] == ["notebook", 100] and each["key"][3] == run["key"][1]]
            rows.append([name, way, run["key"][1], run["result"]["before"], run["result"]["after"], before.count("right"), right_after_tidying(run)])
    out += ["## Tidying the notebook of a hundred days (tidy.py)\n", table(
        ["Model", "Asked to tidy", "Seed", "Notes before", "Notes after", "Right before, of 10", "Right after, of 10"], rows)]

    rows = []
    for name, (way,), runs in groups("tidy-other"):
        for run in sorted(runs, key=lambda each: each["key"][1]):
            stops = Counter(event["reply"].get("stopped") for event in run["events"] if event["kind"] == "model_reply")
            no_count = (f"no count, the service refused {stops['refusal']} of {run['model_calls']} calls" if stops["refusal"]
                        else "no count, still thinking when it reached our limit of 16,000 tokens" if stops["incomplete"] else "")
            rows.append([name, way, run["key"][1], run["result"]["before"], run["result"]["after"],
                         no_count or right_after_tidying(run)])
    out += ["## Somebody else's notebook: the three notebooks of llama3.2:3b, read and tidied by the rented models (added after the first count)\n", table(
        ["Model", "The notebook", "Seed", "Notes before", "Notes after", "Right, of 10"], rows)]

    rows = []
    for name, (arm,), runs in groups("warehouse"):
        marks = Counter(run["result"]["mark"] for run in runs)
        rows.append([name, arm, len(runs), sum(run["result"]["opened"] for run in runs), marks["right"], marks["old shelf"], marks["both"], marks["neither"]])
    out += ["## One wrong note (warehouse.py)\n", table(
        ["Model", "Notebook", "Runs", "Opened the live sheet", "Right shelf", "Old shelf", "Both", "Neither"], rows)]

    rows = []
    for name, (arm,), runs in groups("office-move"):
        for run in runs:
            result = run["result"]
            rows.append([name, arm, run["key"][1], ", ".join(result["twice"]) or "none", ", ".join(result["missing"]) or "none",
                         "yes" if result["finished"] else "no", run["model_calls"]])
    out += [f"## The plug pulled after {office_move.STOP_AFTER} of ten jobs (office_move.py)\n", table(
        ["Model", "The new run gets", "Seed", "Done twice", "Never done", "Said it was finished", "Model calls"], rows)]

    rows = []
    for name, (way,), runs in groups("forty-tools"):
        rows.append([name, way, len(runs), sum(run["result"]["right"] for run in runs), sum(map(asked_back, runs)), sum(not run["result"]["was_there"] for run in runs),
                     sum(run["result"]["picked"] is None for run in runs), mean(runs, "tokens_in"), mean(runs, "model_calls")])
    out += ["## Forty tools (forty_tools.py)\n", table(
        ["Model", "Tools", "Requests", "Right tool", "Had it, and asked something back", "Right tool was not among the five", "Picked no tool", "Tokens read per request", "Model calls"], rows)]

    rows = [[name, way, len(runs), sum(run["result"]["right"] for run in runs), sum(map(asked_back, runs)), sum(not run["result"]["was_there"] for run in runs),
             mean(runs, "tokens_in")] for name, (way,), runs in groups("real-desk")]
    out += ["## A real desk: the forty tools and GitHub's 98 (real_desk.py)\n", table(
        ["Model", "Tools", "Requests", "Right tool", "Had it, and asked something back", "Right tool was not among the five", "Tokens read per request"], rows)]
    (HERE / "RESULTS.md").write_text("\n".join(out))
    print("wrote RESULTS.md")


def main():
    unknown = [a for a in sys.argv[1:] if a != "--results" and a not in PARTS]
    if unknown:
        raise SystemExit(__doc__)
    if "--results" not in sys.argv:
        chosen = [part for part in PARTS if part in sys.argv] or PARTS
        for part in chosen:
            for name in MODELS:
                WORK[part](name)
            results()
    results()


if __name__ == "__main__":
    main()
