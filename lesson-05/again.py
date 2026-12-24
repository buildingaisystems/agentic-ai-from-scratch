"""Once is luck: the same question, asked ten times.

    python3 again.py        from the saved runs of the bike shop desk

No model is called here. For every question it counts how many of the ten tries
were right, and then how often three tries in a row were all right.
"""

import json
from pathlib import Path

import desk

RUNS = Path(__file__).parent / "runs" / "desk"


def tries(name, version, folder=RUNS):
    """For each question the marks of its tries, in order."""
    found = {}
    path = folder / f"{name.replace(':', '-')}.jsonl"
    for run in map(json.loads, open(path)) if path.exists() else []:
        if run["key"][0] == version:
            found.setdefault(run["key"][1], []).append(run["result"]["mark"])
    return found


def in_a_row(marks, how_many=3):
    """Of all the runs of three tries that follow each other, how many were right three times?"""
    windows = [marks[start:start + how_many] for start in range(len(marks) - how_many + 1)]
    return sum(all(mark == "right" for mark in window) for window in windows), len(windows)


def main():
    for path in sorted(RUNS.glob("*.jsonl")):
        name = path.stem
        found = tries(name, 1)
        right = sum(marks.count("right") for marks in found.values())
        total = sum(map(len, found.values()))
        rows = [in_a_row(marks) for marks in found.values()]
        print(f"\n{name}: right {right} of {total} tries. Three in a row all right: "
              f"{sum(row[0] for row in rows)} of {sum(row[1] for row in rows)}")
        always = [each for each, marks in found.items() if marks.count("right") == len(marks)]
        never = [each for each, marks in found.items() if "right" not in marks]
        print(f"  right every time: {len(always)} questions. Never right: {len(never)}. Sometimes: {len(found) - len(always) - len(never)}")
        for question in desk.QUESTIONS:
            marks = found.get(question["id"], [])
            print(f"  {question['id']:<14} {''.join('#' if mark == 'right' else '.' for mark in marks)}  {marks.count('right')} of {len(marks)}")


if __name__ == "__main__":
    main()
