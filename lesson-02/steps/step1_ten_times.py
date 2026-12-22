"""Step 1, ten times: the same question with ten different seeds.

One reply is a story, not a result. This asks the bare question ten times
(no page, no tools) and saves every reply, so you can read what a model
says when it has nothing to look at.

    python3 steps/step1_ten_times.py
"""

import json
import os
import urllib.request
from pathlib import Path

HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
URL = f"http://{HOST}/api/chat"
MODEL = "llama3.2:3b"
SAVED = Path(__file__).parent.parent / "runs" / "step1-ten-times.jsonl"

question = (
    "Refund R-1042 is for $310.00 and has 1 approver's signature. "
    "Does it need a second approver before it is paid?"
)

with open(SAVED, "w") as out:
    for seed in range(1, 11):
        body = {
            "model": MODEL,
            "messages": [{"role": "user", "content": question}],
            "stream": False,
            "options": {"seed": seed},
        }
        request = urllib.request.Request(
            URL,
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=180) as response:
            reply = json.load(response)
        out.write(json.dumps({"seed": seed, "reply": reply}) + "\n")
        text = reply["message"]["content"].replace("\n", " ")
        print(f"seed {seed:>2}: {text[:100]}...")
        print(f"         mentions $247.50: {'247.50' in text}")
