"""Tidy the notebook at night, in two ways.

    python3 tidy.py runs/notebook-100/gemma4-12b-1.jsonl --model gemma4:12b

It takes a notebook that a run of notebook.py left behind after a hundred
days, asks a model to rewrite it, and asks the same ten questions of the
notebook before and after.

    short       "Make this notebook as short as you can."
    with care   what to throw away and what never to throw away
"""

import argparse
import json

import hotel
import model
import notebook
import recall

WAYS = {
    "short": "Here is the notebook of a hotel desk. Make it as short as you can. Write only the new notebook, one note on a line.",
    "with care": (
        "Here is the notebook of a hotel desk. Tidy it. Write only the new notebook, one note on a line. "
        "Throw away what only mattered on one day. If two notes are about the same thing, keep the newer one, which is the lower one. "
        "Never throw away what a guest needs on every visit, or something we promised and have not yet done. "
        "Do not change what a note says."
    ),
}


def last_notebook(path):
    """The notes on the last evening of a saved run."""
    evenings = [event for event in map(json.loads, open(path)) if event["kind"] == "evening"]
    return list(evenings[-1]["notes"].values())


def tidy(ask, way, notes, trace):
    messages = [{"role": "system", "content": WAYS[way]}, {"role": "user", "content": "\n".join(notes) or "(empty)"}]
    trace.add("model_request", messages=messages)
    reply = ask(messages)
    trace.add("model_reply", reply=reply)
    lines = [line.strip().lstrip("-*0123456789. ") for line in (reply["message"].get("content") or "").splitlines()]
    return [line for line in lines if line]


def main():
    parser = argparse.ArgumentParser(description="Tidy the notebook at night.")
    parser.add_argument("run", help="a saved run of notebook.py")
    parser.add_argument("--model", default="gemma4:12b")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    ask = model.local_model(args.model, args.seed, notebook.NUM_CTX)
    before = last_notebook(args.run)
    books = {"before": before, **{way: tidy(ask, way, before, model.Trace(quiet=True)) for way in WAYS}}
    for name, notes in books.items():
        marks = [recall.mark(question, recall.ask_later(ask, "\n".join(notes), question, model.Trace(quiet=True)))
                 for question in hotel.QUESTIONS]
        print(f"\n{name}: {len(notes)} notes, right {marks.count('right')} of {len(marks)}")
        print("  " + "\n  ".join(notes))


if __name__ == "__main__":
    main()
