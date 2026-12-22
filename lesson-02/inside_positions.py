"""Positions: which words of the refund request sit near each other?

The chat models in this lesson do not let us read their inner positions out. So this file asks a second,
small model whose only job is to turn text into a position (an "embedding"), and measures how close the
words of our request are to each other. Lesson 3 is built on the same model.

    ollama pull nomic-embed-text
    python3 inside_positions.py

It prints each word's two nearest neighbours and saves everything to runs/inside-positions.json.
"""

import json
import os
import urllib.request
from pathlib import Path

HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
MODEL = "nomic-embed-text"

# Words taken from the request this lesson sends, plus four that have nothing to do with it.
WORDS = [
    "refund", "paid", "dollars", "approver", "signature", "policy", "page", "pages",
    "read", "list", "decide", "decision", "company", "finance", "tools",
    "banana", "guitar", "ocean", "Tuesday",
]


def positions(words):
    """One position (a long list of numbers) for each word."""
    body = {"model": MODEL, "input": words}
    request = urllib.request.Request(
        f"http://{HOST}/api/embed",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.load(response)["embeddings"]


def closeness(a, b):
    """1.0 means the two positions point the same way. Near 0 means they have nothing in common."""
    dot = sum(x * y for x, y in zip(a, b))
    length_a = sum(x * x for x in a) ** 0.5
    length_b = sum(y * y for y in b) ** 0.5
    return dot / (length_a * length_b)


def main():
    where = positions(WORDS)
    print(f"{len(WORDS)} words, each at a position made of {len(where[0])} numbers\n")
    table = {}
    for word, here in zip(WORDS, where):
        others = []
        for other, there in zip(WORDS, where):
            if other != word:
                others.append((round(closeness(here, there), 3), other))
        others.sort(reverse=True)
        table[word] = others
        print(f"{word:<10} nearest: {others[0][1]} {others[0][0]:.2f}, {others[1][1]} {others[1][0]:.2f}"
              f"    farthest: {others[-1][1]} {others[-1][0]:.2f}")

    out = Path(__file__).parent / "runs" / "inside-positions.json"
    out.write_text(json.dumps({"model": MODEL, "numbers_per_position": len(where[0]), "words": WORDS,
                               "closeness": table, "positions": where}))
    print("\nsaved", out.name)


if __name__ == "__main__":
    main()
