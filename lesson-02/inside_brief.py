"""Can firmer instructions move the small model's first choice?

The small model names the tool "decide" on its first call, before it has read
anything. This sends that first call ten times with the usual brief, and ten
times with a brief that spells out the order, and prints the model's chances
at the piece where the tool's name starts.

    python3 inside_brief.py

What we found (saved in runs/inside-brief-test.json): the ordered brief moved
"dec" from about 99.8% to about 91% and "list" from almost nothing to about 9%.
The model still went for decide first in ten tries out of ten.
"""

import json
import math
import urllib.request
from pathlib import Path

import agent

HERE = Path(__file__).parent
MODEL = "llama3.2:3b"
BRIEFS = {
    "original": agent.BRIEF,
    "ordered": (
        "You help a finance team decide whether a refund can be paid. "
        "First call list_pages. Then call read_page on the current refund policy. "
        "Only after you have read it, call decide."
    ),
}


def first_call(brief, seed):
    receipt = json.loads((HERE / "receipt.json").read_text())
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": brief},
            {"role": "user", "content": agent.QUESTION.format(**receipt)},
        ],
        "tools": agent.TOOLS,
        "stream": False,
        "logprobs": True,
        "top_logprobs": 8,
        "options": {"seed": seed, "num_predict": 300},
    }
    request = urllib.request.Request(
        agent.URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.load(response)


def main():
    saved = {}
    for label, brief in BRIEFS.items():
        rows = []
        for seed in range(1, 11):
            reply = first_call(brief, seed)
            asked = [call["function"]["name"] for call in (reply["message"].get("tool_calls") or [])]
            # the piece where the tool's name starts: the first one whose top choices include a tool's name
            chances = None
            for piece in reply["logprobs"][:8]:
                tops = {top["token"]: round(math.exp(top["logprob"]) * 100, 1) for top in piece["top_logprobs"]}
                if any(name in tops for name in ("dec", "read", "list")):
                    chances = tops
                    break
            rows.append({"seed": seed, "asked": asked, "text": reply["message"].get("content", "")[:60], "name_piece": chances})
            print(f"{label:<9} seed {seed:>2}: asked for {', '.join(asked) or 'nothing (wrote text)'}; chances {chances}")
        saved[label] = rows
    (HERE / "runs" / "inside-brief-test.json").write_text(json.dumps(saved, indent=1))
    print("saved inside-brief-test.json")


if __name__ == "__main__":
    main()
