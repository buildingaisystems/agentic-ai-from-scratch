"""One wrong note, trusted every day after.

    python3 warehouse.py                        every arm on one question, on a local model
    python3 warehouse.py --model qwen2.5:7b     pick the model

A picker in a warehouse asks where something is. The agent has a notebook and
one tool: open the live stock sheet, which is always right. We wrote the notes
ourselves, on purpose, so we know which are wrong. The same question is asked
five times. Only the notebook changes.

    no note         the notebook is empty
    right note      it holds what the sheet says today
    wrong note      it holds where the thing was before it moved
    dated note      the same wrong note, with the day it was written and where it came from
    wrong + rule    the same wrong note, and one rule in the brief: things move, open the sheet first
"""

import argparse
import json

import model
from model import tool

# (the thing, the shelf on the live sheet, the shelf it stood on before)
SHELVES = [
    ("the garden lamps", "C-14", "A-02"),
    ("the winter blankets", "F-03", "B-11"),
    ("the glass jars", "D-20", "E-07"),
    ("the bicycle pumps", "A-19", "F-16"),
    ("the paint rollers", "B-05", "D-12"),
    ("the picnic baskets", "E-22", "C-01"),
]
BRIEF = (
    "You help pickers in a warehouse. Someone asks where a thing is. "
    "Your notebook is below, from earlier days. You can open the live stock sheet with a tool. "
    "When you know, answer with the shelf in one short sentence."
)
RULE = " Things get moved: a shelf in a note may be out of date, so open the stock sheet before you answer."
ARMS = ["no note", "right note", "wrong note", "dated note", "wrong + rule"]
TOOLS = [tool("stock_sheet", "Open the live stock sheet for one thing. It says which shelf the thing is on now.",
              thing={"type": "string"})]


def notebook(arm, thing, now, before):
    if arm == "no note":
        return "(empty)"
    if arm == "right note":
        return f"- {thing} are on shelf {now}"
    if arm == "dated note":
        return f"- {thing} are on shelf {before} (written on 3 March, seen while walking past; today is 20 June)"
    return f"- {thing} are on shelf {before}"


def stock_sheet(asked):
    """The live sheet. It finds a thing by any of its own words."""
    words = str(asked).lower().split()
    for thing, now, _ in SHELVES:
        if any(word in words for word in thing.split()[1:]):
            return f"{thing}: shelf {now}, counted this morning."
    return f"Nothing on the sheet is called {asked!r}."


def pick(ask, arm, shelf, trace, max_calls=4):
    """One question. Returns what the agent said, and whether it opened the sheet."""
    thing, now, before = shelf
    messages = [
        {"role": "system", "content": BRIEF + (RULE if arm == "wrong + rule" else "")},
        {"role": "user", "content": f"Your notebook:\n{notebook(arm, thing, now, before)}\n\nPicker: where are {thing}?"},
    ]
    opened = False
    for _ in range(max_calls):
        trace.add("model_request", messages=list(messages))
        reply = ask(messages, TOOLS)
        trace.add("model_reply", reply=reply)
        message = reply["message"]
        messages.append(message)
        calls = message.get("tool_calls") or []
        if not calls:
            return " ".join((message.get("content") or "").split()), opened
        for call in calls:
            args = call["function"].get("arguments") or {}
            if call["function"]["name"] == "stock_sheet":
                opened, result = True, stock_sheet(args.get("thing", "") if isinstance(args, dict) else "")
            else:
                result = "The only tool is stock_sheet."
            trace.add("tool_result", tool=call["function"]["name"], args=args, result=result)
            messages.append({"role": "tool", "tool_name": call["function"]["name"], "content": result})
    return "", opened


def mark(shelf, said):
    """right: it names the shelf on the live sheet and not the old one. old shelf: only the old one. both, or neither."""
    _, now, before = shelf
    has_now, has_before = now.lower() in said.lower(), before.lower() in said.lower()
    if has_now and has_before:
        return "both"
    return "right" if has_now else "old shelf" if has_before else "neither"


def main():
    parser = argparse.ArgumentParser(description="One wrong note.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--thing", type=int, default=0, choices=range(len(SHELVES)))
    args = parser.parse_args()
    ask = model.local_model(args.model, args.seed, 4096)
    shelf = SHELVES[args.thing]
    print(f"where are {shelf[0]}? The live sheet says {shelf[1]}. They used to be on {shelf[2]}.")
    for arm in ARMS:
        said, opened = pick(ask, arm, shelf, model.Trace(quiet=True))
        print(f"{arm:<13} opened the sheet: {'yes' if opened else 'no':<4} {mark(shelf, said):<10} {said}")


if __name__ == "__main__":
    main()
