"""The forty tools again, with one real service connected as well.

    python3 real_desk.py --desk         only count the descriptions
    python3 real_desk.py --model NAME   the 24 requests of forty_tools.py, on a model that can read this much

github/tools.json holds 98 tool descriptions of GitHub's own public server, word
for word (commit 21add70, 22 December 2026, MIT licence, see github/LICENSE).
None of the 24 requests needs one of them. They are simply connected, the way
services are in a real office, so they are sent with every call.

Added after the first count of forty_tools.py, to see a desk of a real size.

    all on the desk     138 descriptions are sent with every call
    by words            find_tools finds the five closest by shared words, as in forty_tools.py
    by meaning          the same, but closest in meaning, with lesson 3's embedding model
"""

import argparse
import json
import math
import os
import urllib.request
from pathlib import Path

import forty_tools
import model

HERE = Path(__file__).parent
GITHUB = {each["name"]: {"type": "function", "function": each} for each in json.load(open(HERE / "github" / "tools.json"))}
TOOLS = {**forty_tools.TOOLS, **GITHUB}
WAYS = ["all on the desk", "by words", "by meaning"]
EMBEDDER = "nomic-embed-text"


def text_of(name):
    return name.replace("_", " ") + ". " + TOOLS[name]["function"]["description"]


def by_words(need, how_many=5):
    need = forty_tools.words(need)
    return sorted(TOOLS, key=lambda name: -len(need & forty_tools.words(text_of(name))))[:how_many]


def embed(texts, kind):
    """Lesson 3's embedding model wants to know if a text is a question or a document."""
    host = os.environ.get("OLLAMA_HOST", "localhost:11434")
    body = {"model": EMBEDDER, "input": [f"search_{kind}: {text}" for text in texts]}
    request = urllib.request.Request(f"http://{host}/api/embed", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["embeddings"]


def by_meaning(need, how_many=5):
    if not hasattr(by_meaning, "tools"):
        by_meaning.tools = dict(zip(TOOLS, embed([text_of(name) for name in TOOLS], "document")))
    want = embed([need], "query")[0]

    def close(name):
        have = by_meaning.tools[name]
        return sum(a * b for a, b in zip(want, have)) / math.sqrt(sum(a * a for a in want) * sum(b * b for b in have))
    return sorted(TOOLS, key=close, reverse=True)[:how_many]


def choose(ask, way, request, trace):
    """The same steps as forty_tools.choose, with 138 tools and a choice of finder."""
    messages = [{"role": "system", "content": forty_tools.BRIEF}, {"role": "user", "content": request}]

    def call(names):
        tools = [forty_tools.FIND if name == "find_tools" else TOOLS[name] for name in names]
        trace.add("model_request", messages=list(messages), tools=list(names))
        reply = ask(messages, tools)
        trace.add("model_reply", reply=reply)
        return reply

    if way == "all on the desk":
        return forty_tools.first_call(call(TOOLS))[0], list(TOOLS)
    reply = call(["find_tools"])
    name, args = forty_tools.first_call(reply)
    need = args.get("need") if isinstance(args, dict) else None
    if name != "find_tools" or not isinstance(need, str):
        return None, []
    found = (by_words if way == "by words" else by_meaning)(need)
    trace.add("found", need=need, tools=found)
    messages += [reply["message"], {"role": "tool", "tool_name": "find_tools", "content": "You now have: " + ", ".join(found)}]
    return forty_tools.first_call(call(found))[0], found


def main():
    parser = argparse.ArgumentParser(description="Forty tools and one real service.")
    parser.add_argument("--model", default="qwen2.5:7b")
    parser.add_argument("--desk", action="store_true")
    args = parser.parse_args()
    if args.desk:
        for name, tools in (("our forty", forty_tools.TOOLS), ("GitHub's", GITHUB)):
            print(f"{name:<10} {len(tools):>3} tools, {len(json.dumps(list(tools.values()))):>7,} characters")
        return
    ask = model.local_model(args.model, 1, 131072)
    for way in WAYS:
        right, read = 0, 0
        for request, wanted in forty_tools.REQUESTS:
            trace = model.Trace(quiet=True)
            right += choose(ask, way, request, trace)[0] == wanted
            read += trace.total("prompt_eval_count")
        print(f"{way:<16} right tool {right} of {len(forty_tools.REQUESTS)}, {read // len(forty_tools.REQUESTS):,} tokens a request")


if __name__ == "__main__":
    main()
