"""Search by exact words.

Split every text into words. Score a text by the words it shares with the
question. A word that is in almost every text ("the") counts for almost
nothing. A word that is in only one text ("descale") counts for a lot.

    python3 word_search.py "descale the kettle"
    python3 word_search.py "locked out"

Try the second one. It finds a page that says "locked out", and that is
the wrong page. The page with the answer says "pause the account".
"""

import math
import re
import sys
from collections import Counter

import passages


def words(text):
    """The words of a text, in lower case. "Kettle" and "kettle." are the same word."""
    return re.findall(r"[a-z0-9]+", text.lower())


def index(texts):
    """Prepare the texts once: the words of each, and in how many texts each word is."""
    word_sets = {source: set(words(text)) for source, text in texts.items()}
    spread = Counter(word for word_set in word_sets.values() for word in word_set)
    return word_sets, spread


def search(query, prepared, top=5):
    """The texts that share the most with the query, best first: [(source, score), ...]."""
    word_sets, spread = prepared
    asked = set(words(query))
    scores = {}
    for source, word_set in word_sets.items():
        shared = asked & word_set
        if shared:      # a rare word is worth more than a common one
            scores[source] = sum(math.log(len(word_sets) / spread[word]) for word in shared)
    best = sorted(scores, key=scores.get, reverse=True)[:top]
    return [(source, round(scores[source], 2)) for source in best]


def main():
    query = " ".join(sys.argv[1:]) or "locked out"
    pages = passages.load_pages()
    prepared = index(pages)
    print("query:", query)
    for source, score in search(query, prepared):
        shared = sorted(set(words(query)) & prepared[0][source])
        print(f"  {score:>6}  {source:<36} shares: {', '.join(shared)}")


if __name__ == "__main__":
    main()
