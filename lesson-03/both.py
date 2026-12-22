"""Both together: word search and meaning search in one result.

Word search finds exact names and misses other wording. Meaning search
finds other wording and can miss an exact name. Run both, then add up
where each passage finished.

    python3 both.py "locked out"
    python3 both.py "Schedule C"

A passage gets 1 / (60 + its place) from each search, and the two are
added. First place in one search is worth a little more than second. A
good place in both searches beats a first place in only one. The 60 is
the usual choice for this sum. It keeps one first place from deciding
everything.
"""

import sys
from collections import Counter

import meaning_search
import passages
import word_search


def search(query, prepared, vectors, top=5):
    """The best passages by words and by meaning together: [(source, score), ...]."""
    points = Counter()
    by_words = word_search.search(query, prepared, top=50)
    by_meaning = meaning_search.search(query, vectors, top=50)
    for results in (by_words, by_meaning):
        for place, (source, _) in enumerate(results, start=1):
            points[source] += 1 / (60 + place)
    return [(source, round(score, 4)) for source, score in points.most_common(top)]


def main():
    query = " ".join(sys.argv[1:]) or "locked out"
    texts = passages.load()
    prepared = word_search.index(texts)
    vectors = meaning_search.load_vectors(texts)
    print("query:", query)
    for name, results in [
        ("words", word_search.search(query, prepared)),
        ("meaning", meaning_search.search(query, vectors)),
        ("both", search(query, prepared, vectors)),
    ]:
        print(f"  {name:<8}", ", ".join(source for source, _ in results))


if __name__ == "__main__":
    main()
