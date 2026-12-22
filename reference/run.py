"""Run the finished code of lessons 2 and 3 on the rented model. You do not need this to follow the course.

    python3 run.py check       free: the key works, how much the model reads, how many tokens the long pastes are
    python3 run.py pilot       a few paid runs of every kind, then what all of it would cost
    python3 run.py lesson2     the finished agent of lesson 2: ten tries of each setup
    python3 run.py lesson3     every design of lesson 3 on every question: three tries each
    python3 run.py table2      lesson 2's table for these runs, from the saved runs
    python3 run.py spent       what has been spent so far, by kind of run

It needs ANTHROPIC_API_KEY, and for lesson 3 the same local server as the lesson, because search by
meaning turns each question into numbers on your own computer.

A run that is saved is never repeated, so this can be stopped and started again. The lesson files are
used as they are: this file only chooses what to run and where to save it.
"""

import importlib.util
import json
import statistics
import sys
import time
from pathlib import Path

import anthropic

import claude_model

HERE = Path(__file__).parent
ROOT = HERE.parent
NAME = claude_model.MODEL
TRIES = [1, 2, 3]                   # lesson 3: runs per question and design. The API has no seed to set
PASTE_COUNT = HERE / "paste-tokens.json"


class GiveUp(Exception):
    """Stop everything: going on could waste money or cannot work."""


def lesson2():
    spec = importlib.util.spec_from_file_location("lesson2_agent", ROOT / "lesson-02" / "agent.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def lesson3():
    """The lesson 3 files, imported from their own folder."""
    if str(ROOT / "lesson-03") not in sys.path:
        sys.path.insert(0, str(ROOT / "lesson-03"))
    import agent, look_around, paste_all, rag, run_all
    return agent, look_around, paste_all, rag, run_all


def careful(label, run):
    """Make one run. Waits and tries again when the API or the local server is busy. Gives up on anything else."""
    for wait in (0, 60, 120, 300, 600):
        time.sleep(wait)
        try:
            return run(claude_model.claude_model(label))
        except claude_model.BudgetReached as stop:
            raise GiveUp(str(stop))
        except claude_model.Refused as refusal:
            print(f"  {refusal}. Not saved.", flush=True)
            return None
        except (anthropic.RateLimitError, anthropic.APIConnectionError, anthropic.InternalServerError, OSError) as error:
            print(f"  {label}: {type(error).__name__}. Waiting, then trying again.", flush=True)
        except anthropic.APIStatusError as error:       # a wrong key, no credit, a request the API will not take
            raise GiveUp(f"{label}: the API said {error.status_code}: {error.message}")
    raise GiveUp(f"{label}: no reply after five tries")


def by_kind(prefix=""):
    """Dollars and calls in spend.jsonl, grouped by the folder part of each run's name."""
    groups = {}
    if claude_model.LEDGER.exists():
        for line in map(json.loads, open(claude_model.LEDGER)):
            if line["run"].startswith(prefix):
                kind, run = line["run"].rsplit("/", 1)
                group = groups.setdefault(kind, {})
                group[run] = group.get(run, 0) + line["dollars"]
    return groups


# ---------------------------------------------------------------- lesson 2

def run_lesson2(tries=range(1, 11), setups=("off", "read", "seen")):
    agent = lesson2()
    done = 0
    for number in tries:
        for guard in setups:
            path = ROOT / "lesson-02" / "runs" / NAME / f"guard-{guard}-{number:02d}.jsonl"
            if path.exists():
                continue
            found = careful(f"lesson-02/guard-{guard}/{number:02d}", lambda ask: agent.run(ask, quiet=True, guard=guard))
            if found:
                result, trace = found
                trace.events[-1].update(model=NAME, guard=guard)
                trace.save(path)
                done += 1
                print(f"  {path.name}: {result['outcome']}, pages {result['pages']}, {result['model_calls']} calls, "
                      f"{result['tokens_in']} in, {result['tokens_out']} out", flush=True)
    print(f"lesson 2: {done} new runs. ${claude_model.spent():.2f} spent in all.", flush=True)


def table2():
    """Lesson 2's table for the rented model, from its saved runs, with what a run cost. Nothing is called."""
    sys.path.insert(0, str(ROOT / "lesson-02"))
    import run_all as counts            # lesson 2's own counting file
    folder = ROOT / "lesson-02" / "runs" / NAME
    rows, everything = [], 0.0
    for guard in counts.SETUPS:
        paths = [folder / f"guard-{guard}-{number:02d}.jsonl" for number in range(1, counts.REPEATS + 1)]
        if not all(path.exists() for path in paths):
            raise GiveUp(f"lesson 2, guard {guard}: not every run is saved yet")
        steps = [[json.loads(line) for line in open(path)] for path in paths]
        results = [run[-1] for run in steps]
        dollars = [sum(step["reply"]["claude"]["dollars"] for step in run if step["kind"] == "model_reply") for run in steps]
        everything += sum(dollars)
        decided = [r for r in results if r["outcome"] == "decided"]
        rows.append([
            NAME, guard, len(results),
            sum(1 for r in decided if r["second_approver_needed"]),
            sum(1 for r in decided if not r["second_approver_needed"]),
            sum(1 for r in results if r.get("held_by") == "model"),
            sum(1 for r in results if r.get("held_by") == "code"),
            sum(1 for r in results if not r["pages"]),
            sum(1 for r in results if counts.CURRENT in r["pages"]),
            sum(1 for r in results if "policy-register.md" in r["pages"]),
            f"{statistics.mean(r['model_calls'] for r in results):.1f}",
            f"{statistics.mean(r['tokens_in'] for r in results):.0f}",
            f"{statistics.mean(r['tokens_out'] for r in results):.0f}",
            f"{statistics.median(r['seconds'] for r in results):.1f}",
            f"{statistics.mean(dollars):.4f}",
        ])
    head = ["Model", "Guard", "Runs", "Said yes", "Said no", "Model said it cannot tell", "Code stopped it",
            "Read no page", "Read the current policy", "Read the register", "Model calls per run", "Tokens in per run",
            "Tokens out per run", "Seconds per run (middle run)", "Dollars per run"]
    lines = ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"]
    lines += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    lines += ["", f"All {sum(row[2] for row in rows)} runs together: ${everything:.2f}. "
              f"Price on the day: ${claude_model.PRICE['input_tokens']:.2f} for a million tokens in, "
              f"${claude_model.PRICE['output_tokens']:.2f} for a million tokens out."]
    (ROOT / "lesson-02" / "RESULTS-table-rented.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


# ---------------------------------------------------------------- lesson 3

SIZES = [(60, ["rag-meaning", "agent-search", "paste-all", "rag-both", "look-around"]),
         (600, ["rag-meaning", "rag-both", "look-around"]),
         (6000, ["rag-meaning", "rag-both", "look-around"])]
LONG_PASTE = (600, "paste-all")     # run last: it is most of the bill


def plan(tries=TRIES):
    """Every lesson 3 run, in the order it is made: whole tries first, the long paste at the end."""
    _, _, _, _, run_all = lesson3()
    runs = [(size, design, question, number) for number in tries for size, designs in SIZES
            for design in designs for question in run_all.QUESTIONS]
    return runs + [(*LONG_PASTE, question, number) for number in tries for question in run_all.QUESTIONS]


def saved_path(size, design, question, number):
    _, _, _, _, run_all = lesson3()
    return run_all.run_folder(size, NAME, design) / f"{question['id']}-try{number}.jsonl"


def one3(size, design, question, number):
    """One run of one design, with the lesson's own code. Saved if it finishes."""
    agent, look_around, paste_all, rag, run_all = lesson3()
    path = saved_path(size, design, question, number)
    if path.exists():
        return False
    shelf = run_all.library(size)
    text = question["question"]

    def run(ask):
        if design == "rag-meaning":
            return rag.run(ask, text, shelf["search"]["meaning"], shelf["texts"], quiet=True)
        if design == "rag-both":
            return rag.run(ask, text, shelf["search"]["both"], shelf["texts"], quiet=True)
        if design == "agent-search":
            tools = agent.lookups(shelf["search"]["meaning"], shelf["texts"])
            return agent.run(ask, text, agent.BRIEF, agent.TOOLS, tools, quiet=True)
        if design == "look-around":
            return agent.run(ask, text, look_around.BRIEF, look_around.TOOLS, look_around.lookups(shelf["pages"]),
                             quiet=True, max_calls=look_around.MAX_CALLS)
        if design == "paste-all":
            return paste_all.run(ask, text, shelf["pages"], quiet=True)
        raise GiveUp(f"no design called {design}")

    found = careful(f"lesson-03/pages-{size}/{design}/{question['id']}-try{number}", run)
    if not found:
        return False
    _, trace = found
    trace.events[-1].update(question=question["id"], design=design, model=NAME, pages=size)
    trace.events[-1]["try"] = number
    trace.save(path)
    return True


def run_lesson3(runs):
    started, done = time.time(), 0
    for number, (size, design, question, attempt) in enumerate(runs, start=1):
        if one3(size, design, question, attempt):
            done += 1
            if done % 20 == 0:
                print(f"{time.strftime('%H:%M')}  {number} of {len(runs)}  {size} pages  {design}  try {attempt}  "
                      f"({done} new runs in {(time.time() - started) / 60:.0f} minutes, ${claude_model.spent():.2f} spent)",
                      flush=True)
    missing = sum(1 for run in runs if not saved_path(*run).exists())
    print(f"lesson 3: {len(runs)} runs planned, {done} new, {missing} not saved. ${claude_model.spent():.2f} spent in all.",
          flush=True)


def forecast():
    """What the runs still to make would cost, from the mean cost of the runs of the same kind made so far."""
    costs = by_kind("lesson-03/")
    todo, unknown, total = {}, [], 0.0
    for size, design, question, number in plan():
        if not saved_path(size, design, question, number).exists():
            todo[(size, design)] = todo.get((size, design), 0) + 1
    print(f"{'pages':>6}  {'design':<13} {'made':>5} {'each':>8} {'to make':>8} {'will cost':>10}")
    for (size, design), left in todo.items():
        made = costs.get(f"lesson-03/pages-{size}/{design}", {})
        if not made:
            unknown.append((size, design))
            continue
        each = statistics.mean(made.values())
        total += each * left
        print(f"{size:>6}  {design:<13} {len(made):>5} {each:>8.4f} {left:>8} {each * left:>10.2f}")
    spent = claude_model.spent()
    print(f"spent so far ${spent:.2f}, still to spend about ${total:.2f}, in all about ${spent + total:.2f} "
          f"(cap ${claude_model.CAP:.2f})" + (f". No run yet of: {unknown}" if unknown else ""))


def pilot():
    """A few runs of every kind. They are real runs: saved, and counted in the results."""
    _, _, _, _, run_all = lesson3()
    run_lesson2(tries=[1], setups=["seen"])
    kinds = {}
    for question in run_all.QUESTIONS:
        kinds.setdefault(question["kind"], question)
    two = [kinds["exact_words"], kinds["list"]]
    for size, designs in SIZES:
        for design in designs:
            for question in two if size == 60 else two[:1]:
                made = one3(size, design, question, 1)
                last = json.loads(saved_path(size, design, question, 1).read_text().splitlines()[-1])
                print(f"  {size} pages, {design}, {question['id']}: {'new' if made else 'saved'}, {last['model_calls']} calls, "
                      f"{last['tokens_in']:,} in, {last['tokens_out']:,} out, {last['seconds']} s, answer {last['answer']}", flush=True)
    made = one3(*LONG_PASTE, two[0], 1)
    last = json.loads(saved_path(*LONG_PASTE, two[0], 1).read_text().splitlines()[-1])
    print(f"  600 pages, paste-all, {two[0]['id']}: {last['tokens_in']:,} in, {last['tokens_out']:,} out, "
          f"{last['seconds']} s, answer {last['answer']}", flush=True)
    forecast()


# ---------------------------------------------------------------- free checks

def check():
    """No paid call. Is the key good, how much does the model read, how long are the pastes?"""
    _, _, _, rag, run_all = lesson3()
    client = anthropic.Anthropic()
    info = client.models.retrieve(NAME)
    print(f"{info.id}: reads up to {info.max_input_tokens:,} tokens, writes up to {info.max_tokens:,}")
    if info.max_input_tokens != claude_model.CONTEXT:
        raise GiveUp(f"claude_model.CONTEXT says {claude_model.CONTEXT:,}")
    counts = {}
    question = run_all.QUESTIONS[0]["question"]
    for size in run_all.FOLDERS:
        pages = run_all.library(size)["pages"]
        everything = rag.show(pages, sorted(pages))
        characters = sum(map(len, pages.values()))
        try:
            counted = client.messages.count_tokens(model=NAME, system=rag.BRIEF, messages=[
                {"role": "user", "content": f"Every page of the help centre:\n\n{everything}\n\nQuestion: {question}"}]).input_tokens
            counts[size] = {"pages": len(pages), "characters": characters, "tokens": counted, "how": "counted by the API"}
        except anthropic.APIStatusError as error:
            counts[size] = {"pages": len(pages), "characters": characters, "tokens": None,
                            "how": f"the API would not count it: {error.status_code} {error.message[:200]}"}
        print(f"{size:>5} pages: {characters:>10,} characters, {counts[size]['tokens']} tokens ({counts[size]['how']})", flush=True)
        if (counts[size]["tokens"] or 0) > claude_model.CONTEXT:    # too long to send: a note stands in for the runs
            note = run_all.run_folder(size, NAME, "paste-all") / "note.json"
            note.parent.mkdir(parents=True, exist_ok=True)
            note.write_text(json.dumps({
                "status": "does not fit", "tokens_needed": counts[size]["tokens"],
                "model_context_length": claude_model.CONTEXT,
                "how": "tokens needed were counted by the API's own token counter, for the prompt of the first question",
                "reason": "the prompt is longer than the model's context length",
            }, indent=2) + "\n")
    PASTE_COUNT.write_text(json.dumps(counts, indent=2) + "\n")


def show_spent():
    for kind, runs in sorted(by_kind().items()):
        print(f"{kind:<40} {len(runs):>4} runs  ${sum(runs.values()):>7.2f}  ${statistics.mean(runs.values()):.4f} each")
    print(f"in all ${claude_model.spent():.2f} of ${claude_model.CAP:.2f}")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        if what == "check":
            check()
        elif what == "pilot":
            pilot()
        elif what == "lesson2":
            run_lesson2()
        elif what == "lesson3":
            run_lesson3(plan())
            forecast()
        elif what == "forecast":
            forecast()
        elif what == "table2":
            table2()
        elif what == "spent":
            show_spent()
        else:
            raise SystemExit(__doc__)
    except GiveUp as stop:
        raise SystemExit(f"Stopped. {stop}")


if __name__ == "__main__":
    main()
