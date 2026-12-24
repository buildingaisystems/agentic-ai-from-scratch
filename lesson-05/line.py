"""When should it ask a person? Move one line and watch the queue.

    python3 line.py                         from the saved runs of the bike shop desk, version 1
    python3 line.py --version 2

No model is called here. Every saved reply carries a number from 0 to 100: how
sure the model said it was. Draw a line. Above it the answer goes out by itself.
Under it, or if the model asked for a person, it goes to a person.

    alone, right    went out by itself, and was right
    alone, wrong    went out by itself, and was wrong. This is the one that hurts
    to a person     somebody has to read it
"""

import argparse
import json
from pathlib import Path

RUNS = Path(__file__).parent / "runs" / "desk"
LINES = [0, 50, 70, 80, 90, 95, 100]


def replies(path, version):
    return [run["result"] for run in map(json.loads, open(path)) if run["key"][0] == version and run["result"]["said"]]


def queue(results, line):
    """How many go out alone and are right, alone and wrong, and to a person."""
    alone = [each for each in results if each["said"]["sure"] >= line and not each["said"]["hand_over"]]
    right = sum(each["mark"] == "right" for each in alone)
    return right, len(alone) - right, len(results) - len(alone)


def main():
    parser = argparse.ArgumentParser(description="Move one line and watch the queue.")
    parser.add_argument("--version", type=int, default=1)
    args = parser.parse_args()
    for path in sorted(RUNS.glob("*.jsonl")):
        results = replies(path, args.version)
        print(f"\n{path.stem}, version {args.version}, {len(results)} replies")
        print("  line   alone, right   alone, wrong   to a person")
        for line in LINES:
            right, wrong, person = queue(results, line)
            print(f"  {line:>4}   {right:>12}   {wrong:>12}   {person:>11}")


if __name__ == "__main__":
    main()
