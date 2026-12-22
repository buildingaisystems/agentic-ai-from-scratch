"""Search by meaning: turn text into numbers, then compare the numbers.

A small local model reads a text and gives back a list of 768 numbers.
Texts that mean about the same get lists that point the same way.
"locked out" lands near "failed sign-in attempts": no word in common.

    ollama pull nomic-embed-text        once, to get the model
    python3 meaning_search.py "locked out"

The numbers for the passages are computed once and saved in vectors.json.
Only the question is turned into numbers at search time.
"""

import json
import os
import sys
import urllib.request
from pathlib import Path

import passages

HERE = Path(__file__).parent
HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
URL = f"http://{HOST}/api/embed"
MODEL = "nomic-embed-text"
QUERIES = {}    # the numbers of each query asked so far, so no query is sent twice


def embed(texts):
    """Ask the model for the numbers of each text. Returns one list per text."""
    body = {"model": MODEL, "input": texts}
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["embeddings"]


def load_vectors(texts, path=HERE / "vectors.json"):
    """The numbers of every text: {source: [768 numbers]}. Computed once, then read from the file."""
    path = Path(path)
    saved = json.loads(path.read_text()) if path.exists() else {}
    missing = [text for text in texts.values() if text not in saved]
    for start in range(0, len(missing), 50):        # 50 texts per call
        batch = missing[start:start + 50]
        # This model wants to be told which side a text is on: a document or a query.
        vectors = embed(["search_document: " + text for text in batch])
        saved.update(zip(batch, vectors))
        print(f"  embedded {start + len(batch)} of {len(missing)}", end="\r", file=sys.stderr)
    if missing:
        path.write_text(json.dumps(saved))
    return {source: saved[text] for source, text in texts.items()}


def similarity(a, b):
    """Multiply the two lists number by number, and add it all up.

    This model gives lists of length 1, so the sum is the cosine:
    1 means they point the same way, 0 means at right angles.
    """
    return sum(x * y for x, y in zip(a, b))


def search(query, vectors, top=5):
    """The texts closest in meaning to the query, best first: [(source, score), ...]."""
    if query not in QUERIES:
        QUERIES[query] = embed(["search_query: " + query])[0]
    asked = QUERIES[query]
    scores = {source: similarity(asked, vector) for source, vector in vectors.items()}   # compare with everything
    best = sorted(scores, key=scores.get, reverse=True)[:top]
    return [(source, round(scores[source], 3)) for source in best]


def main():
    query = " ".join(sys.argv[1:]) or "locked out"
    texts = passages.load()
    vectors = load_vectors(texts)
    first = next(iter(vectors.values()))
    print(f"{len(vectors)} passages, {len(first)} numbers each, length {similarity(first, first) ** 0.5:.3f}")
    print("query:", query)
    for source, score in search(query, vectors):
        print(f"  {score:.3f}  {source:<28} {texts[source].splitlines()[1][:70]}")


if __name__ == "__main__":
    main()
