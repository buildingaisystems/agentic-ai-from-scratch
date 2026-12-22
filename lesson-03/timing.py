"""Compare with everything: how long does it take as the passages grow?

meaning_search.py compares the question with every passage, one by one.
That is fine for 183 passages. What about a million?

    python3 timing.py

It times one search (multiply, add, sort, take the best five) over 100,
1,000, 10,000 and 100,000 passages, in plain Python, and saves the table
in timing-table.md. The numbers are made up at random with the size the
real model gives, 768. One run on one computer: read it as a rough
timing, not as a benchmark.
"""

import platform
import random
import time
from pathlib import Path

from meaning_search import similarity

HERE = Path(__file__).parent
SIZE = 768          # numbers per passage, as nomic-embed-text gives them
COUNTS = [100, 1_000, 10_000, 100_000]


def random_vector(rng):
    """A list of SIZE random numbers, scaled to length 1 like the real ones."""
    vector = [rng.gauss(0, 1) for _ in range(SIZE)]
    length = sum(x * x for x in vector) ** 0.5
    return [x / length for x in vector]


def main():
    rng = random.Random(1)
    stock = [random_vector(rng) for _ in range(1000)]      # 1,000 different lists, used again and again
    query = random_vector(rng)

    rows = []
    for count in COUNTS:
        vectors = [stock[number % len(stock)] for number in range(count)]
        started = time.perf_counter()
        scores = [similarity(query, vector) for vector in vectors]             # compare with everything
        best = sorted(range(count), key=scores.__getitem__, reverse=True)[:5]  # the best five
        seconds = time.perf_counter() - started
        rows.append((count, seconds))
        print(f"{count:>9,} passages: {seconds:8.3f} seconds for one search")

    per_passage = rows[-1][1] / rows[-1][0]
    lines = ["| Passages | Seconds for one search |", "| --- | --- |"]
    lines += [f"| {count:,} | {seconds:.3f} |" for count, seconds in rows]
    lines += ["",
              f"At this rate one search over 1,000,000 passages would take about {per_passage * 1_000_000:.0f} seconds"
              " (worked out from the last row, not measured).",
              "",
              f"A rough timing: one run, plain Python {platform.python_version()}, no numpy, "
              f"on one {platform.machine()} Mac. {SIZE} random numbers per passage. "
              "Lists are reused above 1,000 passages to save memory."]
    (HERE / "timing-table.md").write_text("\n".join(lines) + "\n")
    print("wrote timing-table.md")


if __name__ == "__main__":
    main()
