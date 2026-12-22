"""Run every design on every question, many times, and count what happened.

    python3 run_all.py              every run that is not saved yet, then RESULTS.md
    python3 run_all.py --results    only write RESULTS.md from the runs saved so far
    python3 run_all.py --quick      one model, one seed, the sixty pages: a trial of a few minutes
    python3 run_all.py --try-long-paste     paste 600 pages into a model that can read that much

One run is a story, not a result. Every run is saved under runs/ with
every step, so each number in RESULTS.md can be traced to the steps that
produced it. A run that is already saved is never repeated, so you can
stop this script and start it again.

The order is the order of the lesson. Part A, sitting 3: search then
write (rag.py) against search as a tool (agent.py). Part B, sitting 4:
paste everything, prepared search, and an agent that looks around, on
60 pages, then on 600, then on 6,000.
"""

import json
import statistics
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

import agent
import citation
import grade
import look_around
import meaning_search
import model
import passages
import paste_all
import rag

HERE = Path(__file__).parent
RUNS = HERE / "runs"
MODELS = ["llama3.2:3b", "qwen2.5:7b", "gemma4:12b", "qwen3.8:27b"]
BIG = ["qwen2.5:7b", "gemma4:12b"]          # the two models that also run on the grown help centres
# One rented model, for reference. It was run once, through ../reference/run.py, and its runs are saved
# here like the others. This script never calls it, so you need no key and no account.
RENTED = ["claude-opus-5-5"]
RENTED_PRICE = "$4.00 for a million tokens in, $20.00 for a million tokens out"     # on the day of the runs
RENTED_HOW = "on 21 December 2026, with version 2.14.0 of the anthropic package, effort set to medium"
SEEDS = {60: [1, 2, 3], 600: [1, 2, 3], 6000: [1, 2, 3]}
FOLDERS = {60: passages.PAGES, 600: HERE / "grown/600/pages", 6000: HERE / "grown/6000/pages"}
VECTORS = {60: HERE / "vectors.json", 600: HERE / "grown/vectors.json", 6000: HERE / "grown/vectors.json"}

# (part, pages, models, designs), most important first.
PLAN = [
    ("A", 60, MODELS, ["rag-meaning", "agent-search"]),
    ("B", 60, MODELS, ["paste-all", "rag-both", "look-around"]),
    ("B", 600, BIG, ["paste-all", "rag-meaning", "rag-both", "look-around"]),
    ("B", 6000, BIG, ["paste-all", "rag-meaning", "rag-both", "look-around"]),
]
DESIGNS = {
    "rag-meaning": "Search by meaning, then write",
    "agent-search": "Agent with search by meaning as a tool",
    "paste-all": "Paste everything",
    "rag-both": "Search by words and meaning, then write",
    "look-around": "Agent that looks around",
}
KINDS = ["exact_words", "other_words", "list", "old_page", "no_answer"]
QUESTIONS = grade.load_questions()
LIBRARY = {}


def server(path, body=None):
    data = json.dumps(body).encode() if body else None
    with urllib.request.urlopen(f"http://{model.HOST}{path}", data=data, timeout=60) as response:
        return json.load(response)


def library(size):
    """Everything one size of help centre needs, loaded once."""
    if size not in LIBRARY:
        folder = FOLDERS[size]
        texts, search = rag.searches(folder, VECTORS[size])
        all_texts, current = citation.load_texts(folder)
        LIBRARY[size] = {"pages": passages.load_pages(folder), "texts": texts, "search": search,
                         "all_texts": all_texts, "current": current}
    return LIBRARY[size]


def run_folder(size, name, design):
    return RUNS / f"pages-{size}" / name.replace(":", "-").replace("/", "-") / design


# ---------------------------------------------------------------- one run

def one(size, name, design, question, seed):
    """One run of one design. Returns the run's steps, with the result as the last step."""
    shelf = library(size)
    text = question["question"]
    if design == "rag-meaning":
        ask = model.local_model(name, seed, rag.NUM_CTX)
        _, trace = rag.run(ask, text, shelf["search"]["meaning"], shelf["texts"], quiet=True)
    elif design == "rag-both":
        ask = model.local_model(name, seed, rag.NUM_CTX)
        _, trace = rag.run(ask, text, shelf["search"]["both"], shelf["texts"], quiet=True)
    elif design == "agent-search":
        ask = model.local_model(name, seed, agent.NUM_CTX)
        tools = agent.lookups(shelf["search"]["meaning"], shelf["texts"])
        _, trace = agent.run(ask, text, agent.BRIEF, agent.TOOLS, tools, quiet=True)
    elif design == "look-around":
        ask = model.local_model(name, seed, look_around.NUM_CTX)
        tools = look_around.lookups(shelf["pages"])
        _, trace = agent.run(ask, text, look_around.BRIEF, look_around.TOOLS, tools, quiet=True,
                             max_calls=look_around.MAX_CALLS)
    elif design == "paste-all" and size == 60:
        ask = model.local_model(name, seed, paste_all.NUM_CTX)
        _, trace = paste_all.run(ask, text, shelf["pages"], quiet=True)
    elif design == "paste-all":     # a very long paste: room for the prompt and the reply, and up to an hour to wait
        ask = model.local_model(name, seed, paste_tokens(size, name) + 4000, timeout=3600)
        _, trace = paste_all.run(ask, text, shelf["pages"], quiet=True)
    trace.events[-1].update(question=question["id"], design=design, model=name, seed=seed, pages=size)
    return trace


def saved_or_run(size, name, design, question, seed):
    """Run once and save, unless it is saved already. A server that is down is waited for."""
    path = run_folder(size, name, design) / f"{question['id']}-seed{seed}.jsonl"
    if path.exists():
        return
    for wait in (0, 30, 60, 120, 300, 600, 900):
        time.sleep(wait)
        try:
            if design == "paste-all" and not paste_fits(size, name):
                return
            trace = one(size, name, design, question, seed)
        except OSError as error:        # no server, or no reply in ten minutes
            print(f"  {path.name}: {error}. Waiting, then trying again.", flush=True)
            continue
        except Exception as error:      # anything else: leave this run for the next start
            print(f"  {path.name}: {type(error).__name__}: {error}. Skipped.", flush=True)
            return
        trace.save(path)        # the first run that finishes is the one that counts
        return
    print(f"  {path.name}: gave up. Start run_all.py again to retry.", flush=True)


def context_length(name):
    """The most tokens this model can read, as the server reports it."""
    info = server("/api/show", {"model": name})["model_info"]
    return next(value for key, value in info.items() if key.endswith(".context_length"))


def paste_tokens(size, name):
    """About how many tokens every page of this help centre is, for this model.

    Worked out from the model's own 60-page runs: tokens counted per character of page text.
    Returns None until those runs are saved.
    """
    small = [json.loads(path.read_text().splitlines()[-1])
             for path in run_folder(60, name, "paste-all").glob("*.jsonl")]
    if not small:
        return None
    per_character = statistics.median(run["tokens_in"] for run in small) / sum(map(len, library(60)["pages"].values()))
    return round(per_character * sum(map(len, library(size)["pages"].values())))


def paste_fits(size, name):
    """Can every page of this help centre go into one prompt for this model?

    If not, a note with the numbers is saved in place of the runs.
    """
    if size == 60:
        return True
    note = run_folder(size, name, "paste-all") / "note.json"
    needed = paste_tokens(size, name)
    if note.exists() or needed is None:
        return False
    limit = context_length(name)
    fits = needed + 1000 <= limit
    if fits and "--try-long-paste" in sys.argv:
        return True
    note.parent.mkdir(parents=True, exist_ok=True)
    note.write_text(json.dumps({
        "status": "not run" if fits else "does not fit",
        "tokens_needed": needed, "model_context_length": limit,
        "how": "tokens needed are estimated: characters in the pages, times this model's tokens per "
               "character in its 60-page paste-all runs",
        "reason": ("the prompt fits the model's context length on paper. It is only tried when run_all.py "
                   "is started with --try-long-paste, after this note is deleted." if fits else
                   "the prompt is longer than the model's context length"),
    }, indent=2) + "\n")
    return False


def run_everything(plan, models=None, seeds=None):
    todo = [(size, name, design, question, seed)
            for _, size, names, designs in plan
            for name in names if not models or name in models
            for design in designs
            for question in QUESTIONS
            for seed in (seeds or SEEDS[size])]
    started = time.time()
    done_here = 0
    for number, (size, name, design, question, seed) in enumerate(todo, start=1):
        path = run_folder(size, name, design) / f"{question['id']}-seed{seed}.jsonl"
        fresh = not path.exists()
        saved_or_run(size, name, design, question, seed)
        fresh = fresh and path.exists()
        done_here += fresh
        if fresh and done_here % 20 == 0:
            minutes = (time.time() - started) / 60
            print(f"{time.strftime('%H:%M')}  {number} of {len(todo)}  {size} pages  {name}  {design}"
                  f"  ({done_here} new runs in {minutes:.0f} minutes)", flush=True)
    missing = sum(1 for size, name, design, question, seed in todo
                  if not (run_folder(size, name, design) / f"{question['id']}-seed{seed}.jsonl").exists()
                  and not (run_folder(size, name, design) / "note.json").exists())
    print(f"{len(todo)} runs planned, {missing} not saved." + (" Start again to retry them." if missing else ""), flush=True)


# ---------------------------------------------------------------- search alone, no model

def retrieval(size):
    """For each search: is the passage that holds the answer in the top five? Saved once per size."""
    path = RUNS / f"retrieval-{size}.json"
    if path.exists():
        return json.loads(path.read_text())
    shelf = library(size)
    rows = []
    for question in QUESTIONS:
        if not question["line"]:
            continue
        [target] = [source for source, text in shelf["texts"].items() if question["line"] in text]
        for name, search in shelf["search"].items():
            ranked = [source for source, _ in search(question["question"], 50)]
            rows.append({"pages": size, "question": question["id"], "kind": question["kind"], "search": name,
                         "target": target, "place": ranked.index(target) + 1 if target in ranked else None,
                         "top5": ranked[:5]})
    RUNS.mkdir(exist_ok=True)
    path.write_text(json.dumps(rows, indent=1) + "\n")
    return rows


# ---------------------------------------------------------------- the tables

def load_runs():
    """The last step of every saved run, with its marks."""
    runs = []
    for path in sorted(RUNS.glob("pages-*/*/*/*.jsonl")):
        run = json.loads(path.read_text().splitlines()[-1])
        question = next(q for q in QUESTIONS if q["id"] == run["question"])
        shelf = library(run["pages"])
        run.update(grade.grade(question, run["answer"], shelf["all_texts"], shelf["current"]), kind=question["kind"])
        runs.append(run)
    return runs


def table(head, rows):
    lines = ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"]
    return lines + ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows] + [""]


def tables(runs, size, designs, names):
    """Three tables for one size: right answers by kind of question, citations, and cost."""
    right, cited, cost = [], [], []
    for name in names:
        for design in designs:
            mine = [r for r in runs if (r["pages"], r["model"], r["design"]) == (size, name, design)]
            note = run_folder(size, name, design) / "note.json"
            if not mine and note.exists():
                told = json.loads(note.read_text())
                right.append([name, DESIGNS[design], f"{told['status']}: about {told['tokens_needed']:,} tokens "
                              f"needed, the model reads {told['model_context_length']:,}"] + [""] * 7)
            if not mine:
                continue
            by_kind = [f"{sum(r['right'] for r in mine if r['kind'] == kind)} of {sum(r['kind'] == kind for r in mine)}"
                       for kind in KINDS]
            odd = sum(r["right"] and r["kind"] != "no_answer" and not r["answer"]["found"] for r in mine)
            right.append([name, DESIGNS[design], len(mine), f"{sum(r['right'] for r in mine)} of {len(mine)}"]
                         + by_kind + [odd])
            marks = Counter(r["citation"] for r in mine)
            with_answer = [r for r in mine if r["kind"] != "no_answer"]
            yes_no = Counter(r["yes_no"] for r in mine if r["kind"] == "old_page")
            cited.append([name, DESIGNS[design], marks["line found"], marks["line not found"], marks["old version"],
                          marks["no such source"], marks["no citation"], marks["no answer"],
                          f"{sum(bool(r['page_right']) for r in with_answer)} of {len(with_answer)}",
                          f"{yes_no['right']} of {sum(yes_no.values())}"])
            cost.append([name, DESIGNS[design],
                         f"{statistics.mean(r['model_calls'] for r in mine):.1f}",
                         f"{statistics.mean(r['tokens_in'] for r in mine):,.0f}",
                         f"{statistics.mean(r['tokens_out'] for r in mine):.0f}",
                         f"{statistics.median(r['seconds'] for r in mine):.1f}",
                         sum(r["prompts_cut"] > 0 for r in mine), sum(r["replies_cut"] > 0 for r in mine),
                         sum(r["server_errors"] > 0 for r in mine)])
    lines = ["Right answers, by kind of question:", ""]
    lines += table(["Model", "Design", "Runs", "Right", "Exact words", "Other words", "List", "Old page", "No answer",
                    "Counted right, but said not found"], right)
    if cited:
        lines += ["Citations, counted over the same runs:", ""]
        lines += table(["Model", "Design", "Line found", "Line not found", "Old version", "No such source",
                        "Said not found", "No usable answer", "Cited the right page (questions with an answer)",
                        "Old page: right yes or no"], cited)
        lines += ["What a run cost, and the checks on the server:", ""]
        lines += table(["Model", "Design", "Model calls per run", "Tokens in per run", "Tokens out per run",
                        "Seconds per run (middle run)", "Runs with a prompt cut", "Runs with a reply cut",
                        "Runs with a server error"], cost)
    return lines


def by_kind(runs, size, designs, names):
    """One row per model, design and kind of question: marks, citations and cost."""
    rows = []
    for name in names:
        for design in designs:
            for kind in KINDS:
                mine = [r for r in runs if (r["pages"], r["model"], r["design"], r["kind"]) == (size, name, design, kind)]
                if not mine:
                    continue
                marks = Counter(r["citation"] for r in mine)
                rows.append([name, DESIGNS[design], kind.replace("_", " "), f"{sum(r['right'] for r in mine)} of {len(mine)}",
                             marks["line found"], marks["line not found"], marks["old version"], marks["no such source"],
                             marks["no citation"], marks["no answer"],
                             "" if kind == "no_answer" else sum(bool(r["page_right"]) for r in mine),
                             f"{statistics.mean(r['model_calls'] for r in mine):.1f}",
                             f"{statistics.mean(r['tokens_in'] for r in mine):,.0f}",
                             f"{statistics.mean(r['tokens_out'] for r in mine):.0f}",
                             f"{statistics.median(r['seconds'] for r in mine):.1f}"])
    return table(["Model", "Design", "Kind of question", "Right", "Line found", "Line not found", "Old version",
                  "No such source", "Said not found", "No usable answer", "Cited the right page",
                  "Model calls per run", "Tokens in per run", "Tokens out per run", "Seconds per run (middle run)"], rows)


def by_question(runs):
    """One row per design, one column per question: how many of its runs were right."""
    lines = ["# Lesson 3: right answers, question by question", "",
             "Written by run_all.py from the saved runs. Each cell: runs that were right, of the runs made.", ""]
    ids = [question["id"] for question in QUESTIONS]
    kinds = "Questions: " + ", ".join(f"{kind.replace('_', ' ')} {group[0]} to {group[-1]}" for kind in KINDS
                                      for group in [[q["id"] for q in QUESTIONS if q["kind"] == kind]] if group)
    for size in FOLDERS:
        rows = []
        for name in MODELS + RENTED:
            for design in DESIGNS:
                mine = [r for r in runs if (r["pages"], r["model"], r["design"]) == (size, name, design)]
                if mine:
                    rows.append([name, DESIGNS[design]] + [
                        f"{sum(r['right'] for r in mine if r['question'] == q)}/{sum(r['question'] == q for r in mine)}"
                        for q in ids])
        if rows:
            lines += [f"## {size:,} pages", "", kinds + ".", ""] + table(["Model", "Design"] + ids, rows)
    (HERE / "RESULTS-by-question.md").write_text("\n".join(lines) + "\n")


def rented_bill():
    """What the rented model's runs cost, from the dollars saved with each of its replies."""
    rows, everything = [], 0.0
    for size in FOLDERS:
        for design in DESIGNS:
            paths = sorted(run_folder(size, RENTED[0], design).glob("*.jsonl"))
            if not paths:
                continue
            replies = [model.saved_replies(path) for path in paths]
            dollars = [sum(reply["claude"]["dollars"] for reply in run) for run in replies]
            thinking = [sum(reply["claude"]["usage"]["output_tokens_details"]["thinking_tokens"] for reply in run)
                        for run in replies]
            everything += sum(dollars)
            rows.append([f"{size:,}", DESIGNS[design], len(paths), f"{statistics.mean(thinking):.0f}",
                         f"{statistics.mean(dollars):.4f}", f"{statistics.mean(dollars) * 1000:,.2f}", f"{sum(dollars):.2f}"])
    if not rows:
        return []
    return ["## What the rented model cost", "",
            f"Every local run above cost nothing but time and electricity. `{RENTED[0]}` is paid for by the token: "
            f"{RENTED_PRICE}. Each of its replies was saved with what it cost. Tokens in and out per run are in the "
            "tables above. Thinking is part of tokens out, and is billed like them.", ""] + table(
            ["Pages", "Design", "Runs", "Thinking tokens per run", "Dollars per run", "Dollars for 1,000 such runs",
             "Dollars for these runs"], rows) + [f"All these runs together: ${everything:.2f}.", ""]


def write_results():
    runs = load_runs()
    lines = ["# Lesson 3: what the runs showed", "",
             "Written by run_all.py from the runs saved under runs/. Nothing here is typed by hand.", "",
             "Right: the answer holds every string the question must include. For a question with no answer: "
             "the reply said found is false. A run with no usable answer is never right. "
             "The last column counts runs where the answer held the right figure while found was false. "
             "They are counted as right, because the rule only looks at the answer text.", "",
             "For the four old-page questions the string is the current figure, not yes or no. "
             "\"Old page: right yes or no\" in the second table counts the runs whose answer also started "
             "with the right word.", "",
             "The citation columns count what citation.py said about the source and the line of each run. "
             "\"Said not found\" has no citation to check. Seconds are rough: they include the server loading a model.", "",
             f"The last rows of a table are `{RENTED[0]}`: one rented model, run once, for reference. "
             "It is not run by run_all.py. What is different about its runs is under \"How it was run\".", ""]
    lines += ["## Part A, sitting 3: search then write, against search as a tool (60 pages)", ""]
    lines += tables(runs, 60, PLAN[0][3], MODELS + RENTED)
    lines += ["The same runs, split by kind of question (12 runs in each row):", ""]
    lines += by_kind(runs, 60, PLAN[0][3], MODELS + RENTED)
    lines += ["## Part B, sitting 4: three ways to find things (60 pages)", "",
              "Prepared search has two rows, one for each search. On 60 pages the rows for search by meaning "
              "are the Part A runs, shown again.", ""]
    lines += tables(runs, 60, PLAN[2][3], MODELS + RENTED)
    for size in (600, 6000):
        lines += [f"## Part B: the same designs on {size:,} pages", ""]
        lines += tables(runs, size, PLAN[2][3], BIG + RENTED)
    lines += ["## Part B, split by kind of question", ""]
    for size in FOLDERS:
        lines += [f"{size:,} pages:", ""] + by_kind(runs, size, PLAN[2][3], MODELS + RENTED)
    errors = Counter(reply["error"][:120] for path in RUNS.glob("pages-*/*/*/*.jsonl")
                     for reply in model.saved_replies(path) if "error" in reply)
    if errors:
        lines += ["## Replies the server could not read", "",
                  "Each of these counted as an empty reply in its run. The text is the server's own.", ""]
        lines += table(["Times", "What the server said"], [[count, text.replace("|", "/")] for text, count in errors.most_common()])

    lines += ["## Search alone, no model", "",
              "In how many of the 16 questions that have an answer is the passage that holds the answer "
              "among the first five results? The search gets the question as it was asked.", ""]
    rows = []
    for size in FOLDERS:
        if not FOLDERS[size].exists():
            continue                # the grown help centres are built by grow.py
        found = retrieval(size)
        for name in ("words", "meaning", "both"):
            mine = [r for r in found if r["search"] == name]
            top5 = [r for r in mine if r["place"] and r["place"] <= 5]
            rows.append([f"{size:,}", name, f"{len(top5)} of {len(mine)}"]
                        + [f"{sum(r['kind'] == kind for r in top5)} of 4" for kind in KINDS[:4]])
    lines += table(["Pages", "Search", "Answer passage in the first five", "Exact words", "Other words", "List", "Old page"], rows)

    timing = HERE / "timing-table.md"
    if timing.exists():
        lines += ["## Compare with everything, timed (timing.py)", "", timing.read_text()]

    lines += rented_bill()

    digests = {entry["name"]: entry["digest"][:12] for entry in server("/api/tags")["models"]}
    seeds = ", ".join(f"{size:,} pages: {len(SEEDS[size])}" for size in SEEDS)
    lines += ["## How it was run", "",
              f"- 20 questions, 4 of each kind. Runs per question, design and model ({seeds}), each with its own seed.",
              "- Thinking is switched off for every local model (think: false in model.py).",
              f"- Context length asked for (num_ctx): {rag.NUM_CTX:,} for search then write, {agent.NUM_CTX:,} for the "
              f"agent with search, {look_around.NUM_CTX:,} for the agent that looks around, {paste_all.NUM_CTX:,} for "
              "paste everything. A run counts as \"prompt cut\" if model.prompt_cut() flags any of its calls.",
              f"- At most {6} model calls for the agent with search, {look_around.MAX_CALLS} for the agent that looks around.",
              f"- Embedding model: `{meaning_search.MODEL}` {digests.get(meaning_search.MODEL + ':latest', 'unknown')}.",
              f"- Models (the runner's name and the first 12 characters of its digest), runner version "
              f"{server('/api/version')['version']}:", ""]
    lines += [f"  - `{name}` {digests.get(name, 'unknown')}" for name in MODELS]
    lines += ["",
              f"The rented model, `{RENTED[0]}`, ran the same files on the same questions through ../reference/run.py, "
              f"{RENTED_HOW}. Four things are different, because its API works that way:", "",
              "- It takes no seed. Its three runs of a question are three tries, not three seeds.",
              "- It decides for itself when to think before it answers. That cannot be switched off. "
              "Thinking counts as tokens out. Its replies may use up to 8,000 tokens, thinking included, "
              "where a local reply may use 1,000.",
              "- It reads up to 1,000,000 tokens in one call. Its documentation says a longer prompt gets an error, "
              "not a silent cut, so no context length was set and \"prompt cut\" is always 0. The 6,000 pages were "
              "counted with its free token counter and never sent. "
              "Its token counts are its own: it counts more tokens than the local models for the same text.",
              "- Its seconds include the trip over the network. They say nothing about the speed of your computer.",
              ""]
    (HERE / "RESULTS.md").write_text("\n".join(lines) + "\n")
    by_question(runs)
    print(f"wrote RESULTS.md and RESULTS-by-question.md from {len(runs)} runs")


def main():
    if "--results" not in sys.argv:
        needed = MODELS[:1] if "--quick" in sys.argv else MODELS      # the quick trial uses the first model only
        missing = [name for name in needed + [meaning_search.MODEL + ":latest"]
                   if name not in [entry["name"] for entry in server("/api/tags")["models"]]]
        if missing:
            raise SystemExit(f"These models are not on this computer: {', '.join(missing)}. Get them with ollama pull.")
        if "--quick" in sys.argv:
            run_everything(PLAN[:2], models=MODELS[:1], seeds=[1])
        elif "--try-long-paste" in sys.argv:        # only the long pastes, first seed first
            long_pastes = [(part, size, names, ["paste-all"]) for part, size, names, _ in PLAN[2:]]
            for seed in SEEDS[600]:
                run_everything(long_pastes, seeds=[seed])
        else:
            run_everything(PLAN)
    write_results()


if __name__ == "__main__":
    main()
