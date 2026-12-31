"""Chapter 2. Counts what code can count: which headlines are 27 to 30 characters long and use no word too often.

    python3 score.py                                  one saved try, all four lists
    python3 score.py runs/headlines/claude-small-1.json

It does not know if a headline is true. One of the lists that fits says "till six", and nobody ever said six.
"""
import json, re, sys


def lines(text):
    """The headlines of a reply, without numbers, dashes or stars in front."""
    return [re.sub(r"^\s*(?:\d+[.)]\s*|[-*]\s+)", "", x).strip().strip("*").strip() for x in text.splitlines() if x.strip()]


def words(headline):
    return set(re.findall(r"[a-z']+", headline.lower()))


def used_too_often(headlines):
    every = [w for h in headlines for w in words(h)]
    return {w for w in every if every.count(w) > 2}


def right(headlines):
    """The headlines that keep both rules."""
    too_often = used_too_often(headlines)
    return [h for h in headlines if 27 <= len(h) <= 30 and not words(h) & too_often]


if __name__ == "__main__":
    file = sys.argv[1] if len(sys.argv) > 1 else "runs/headlines/gpt-small-1.json"
    run = json.load(open(file, encoding="utf-8"))
    print(f"{file}, {run['model']}")
    for name, title in (("one", "first draft"), ("pair", "with a critic"), ("again1", "looked at it again"), ("again", "and again")):
        headlines = lines(run[name])
        good = right(headlines)
        print(f"\n{title}: {len(good)} of 10 right")
        for h in headlines:
            print(f"  {'ok' if h in good else '--'} {len(h):3}  {h}")
