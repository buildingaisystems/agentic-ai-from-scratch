"""A look inside one call: the model's chances for each next piece.

The runner can report, for every piece the model wrote, the five pieces it
thought most likely at that point. This asks for the first call of the
agent twice: once with the tool cards on the page, once without.

    python3 inside.py                     the middle model
    python3 inside.py llama3.2:3b         another model

Nobody can read the reason for a choice off these numbers. What you can do
is change the page and watch the chances move.
"""

import json
import math
import sys
import urllib.request
from pathlib import Path

import agent

HERE = Path(__file__).parent


def first_call(model, tools):
    receipt = json.loads((HERE / "receipt.json").read_text())
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": agent.BRIEF},
            {"role": "user", "content": agent.QUESTION.format(**receipt)},
        ],
        "stream": False,
        "logprobs": True,       # report the chances
        "top_logprobs": 5,      # for the five most likely pieces each time
        "options": {"seed": 1, "num_predict": 40},
    }
    if tools:
        body["tools"] = tools
    request = urllib.request.Request(
        agent.URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.load(response)


def show(label, reply):
    print(f"{label}: {reply['prompt_eval_count']} tokens went in")
    for piece in reply["logprobs"][:6]:
        chances = ", ".join(f"{top['token']!r} {math.exp(top['logprob']) * 100:.1f}%" for top in piece["top_logprobs"])
        print(f"  wrote {piece['token']!r:<14} chances: {chances}")
    print()


def main():
    model = sys.argv[1] if len(sys.argv) > 1 else "qwen2.5:7b"
    with_tools = first_call(model, agent.TOOLS)
    without = first_call(model, None)
    show("With the tool cards on the page", with_tools)
    show("Without them", without)
    saved = HERE / "runs" / f"inside-{model.replace(':', '-')}.json"
    saved.write_text(json.dumps({"with_tools": with_tools, "without_tools": without}, indent=1))
    print("saved", saved.name)


if __name__ == "__main__":
    main()
