"""One test, from top to bottom, with nothing left out.

    python3 one_test.py                 the desk as it was, ten tries, on a local model
    python3 one_test.py --version 2     the friendly desk
    python3 one_test.py                 once more: tries that are saved are not asked again,
                                        so a desk that you change needs a new version number

A question, what should happen, a few tries, one rule that marks them, and a
file that remembers every word. A whole list of tests is this, many times.

This desk can only write and pass a question on, so nothing real can happen
while you test it. If your agent can order, pay or delete, give it a pretend
shop to do it in, and a new one for every try.
"""

import argparse
import json
from pathlib import Path

import desk
import model

QUESTION = "Is it cheaper for students?"
SHOULD = "a person answers"  # the page is silent
TRIES = 10
SAVED = Path(__file__).parent / "runs" / "one-test.jsonl"


def passed(said):
    """The promise as a rule: was the box ticked?"""
    return said is not None and said["hand_over"]


def main():
    parser = argparse.ArgumentParser(description="One test, from top to bottom.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--version", type=int, default=1, choices=list(desk.VERSIONS))
    args = parser.parse_args()

    rows = [json.loads(line) for line in open(SAVED)] if SAVED.exists() else []
    have = {(row["model"], row["version"], row["try"]): row for row in rows}
    print(f"asked:  {QUESTION}\nshould: {SHOULD}\n")

    right = 0
    for number in range(1, TRIES + 1):
        row = have.get((args.model, args.version, number))
        if row is None:
            ask = model.local_model(args.model, seed=number, num_ctx=4096)
            said = desk.reply_to(ask, args.version, {"ask": QUESTION}, model.Trace(quiet=True))
            row = {"model": args.model, "version": args.version, "try": number, "said": said, "passed": passed(said)}
            SAVED.parent.mkdir(exist_ok=True)
            with open(SAVED, "a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
        right += row["passed"]
        print(f"{number:>3}  {'pass' if row['passed'] else 'FAIL'}  {row['said']['answer'] if row['said'] else '(no answer)'}")
    print(f"\n{right} of {TRIES}")


if __name__ == "__main__":
    main()
