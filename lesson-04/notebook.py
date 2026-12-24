"""Give the model a notebook, and two small tools to keep it.

    python3 notebook.py                 read ten days, one at a time, then answer the ten questions
    python3 notebook.py --days 100      a hundred days
    python3 notebook.py --show          print the notebook after every day that changed it

The model sees one day at a time and its own notebook, nothing else. It can
do two things: add a note, or cross one out. Your code keeps the notes in a
list and writes them to a file. That is the whole memory.
"""

import argparse
import json

import hotel
import model
import recall
from model import tool

BRIEF = (
    "You work at the front desk of a small hotel. Tomorrow you will remember nothing except your notebook. "
    "Read today's talk. If something will still matter on a guest's later visit, add a short note with the guest's name. "
    "If a note is no longer true, cross it out. Most talk only matters today and needs no note. "
    "When the notebook is right, say done."
)
TOOLS = [
    tool("add_note", "Write one new note in the notebook.", text={"type": "string"}),
    tool("cross_out", "Cross out one note that is no longer true.", number={"type": "integer"}),
]
NUM_CTX = 16384


def page(notes):
    """The notebook as the model sees it. A crossed out note is gone from the page."""
    return "\n".join(f"{number}. {text}" for number, text in notes.items()) or "(empty)"


def use(notes, name, args):
    """Do what the model asked for. Returns whether it was done, and a sentence for the model."""
    args = args if isinstance(args, dict) else {}
    if name == "add_note":
        text = args.get("text")
        if not isinstance(text, str) or not text.strip():
            return False, "add_note needs a text."
        if text.strip() in notes.values():
            return False, "That note is already in the notebook."
        number = use.last = max([use.last, *notes]) + 1
        notes[number] = text.strip()
        return True, f"Added as note {number}."
    if name == "cross_out":
        try:
            number = int(args.get("number"))
        except (TypeError, ValueError):
            return False, "cross_out needs the number of a note."
        if number not in notes:
            return False, f"There is no note {number}."
        del notes[number]
        return True, f"Note {number} is crossed out."
    return False, f"Not a valid tool: {name}. The tools are add_note and cross_out."


def write_notes(ask, notes, messages, trace, max_calls=4):
    """The loop: the model adds and crosses out until it asks for no tool. It changes notes."""
    for _ in range(max_calls):
        trace.add("model_request", messages=list(messages))
        reply = ask(messages, TOOLS)
        trace.add("model_reply", reply=reply)
        message = reply["message"]
        messages.append(message)
        calls = message.get("tool_calls") or []
        if not calls:
            return
        for call in calls:
            name, args = call["function"]["name"], call["function"].get("arguments") or {}
            done, result = use(notes, name, args)
            trace.add("tool_result", tool=name, args=args, ran=done, result=result)
            messages.append({"role": "tool", "tool_name": name, "content": result})


def end_of_day(ask, notes, number, talk, trace):
    """One day: the notebook as it stands and today's talk, and nothing older."""
    write_notes(ask, notes, [
        {"role": "system", "content": BRIEF},
        {"role": "user", "content": f"Your notebook:\n{page(notes)}\n\nToday's talk.\n{hotel.one_day(number, talk)}"},
    ], trace)


def keep(ask, count, trace, show=False):
    """Read `count` days, one at a time. Returns the notebook as it stands on the last evening."""
    notes = {}
    use.last = 0        # a number is never used twice
    for number, talk in enumerate(hotel.days(count), 1):
        before = dict(notes)
        end_of_day(ask, notes, number, talk, trace)
        trace.add("evening", day=number, notes=dict(notes))
        if show and notes != before:
            print(f"\nevening of day {number}\n{page(notes)}")
    return notes


def main():
    parser = argparse.ArgumentParser(description="A notebook, kept by the model.")
    parser.add_argument("--model", default="qwen2.5:7b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--days", type=int, default=10, choices=hotel.SIZES)
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--save")
    args = parser.parse_args()

    trace = model.Trace(quiet=True)
    ask = model.local_model(args.model, args.seed, NUM_CTX)
    notes = keep(ask, args.days, trace, args.show)
    print(f"\nthe notebook after {args.days} days\n{page(notes)}\n")
    print("keeping it cost", json.dumps(trace.counts()))
    for question in hotel.QUESTIONS:
        later = model.Trace(quiet=True)
        answer = recall.ask_later(ask, page(notes) if notes else "", question, later)
        print(f"{recall.mark(question, answer):<10} {later.total('prompt_eval_count'):>6} tokens  {question['ask']}  {answer}")
    if args.save:
        trace.save(args.save)


if __name__ == "__main__":
    main()
