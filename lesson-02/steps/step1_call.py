"""Step 1: one model call.

Send one question to a model running on this computer and print exactly
what comes back.

    python3 steps/step1_call.py
"""

import json
import os
import time
import urllib.request

# Ollama listens here unless you started it with OLLAMA_HOST set.
HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
URL = f"http://{HOST}/api/chat"
MODEL = "llama3.2:3b"


def ask(messages):
    """Send the messages to the model and return its whole reply."""
    body = {
        "model": MODEL,
        "messages": messages,
        "stream": False,            # wait for the whole reply, then return it
        "options": {"seed": 1},     # the same seed usually gives the same reply
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.load(response)


question = (
    "Refund R-1042 is for $310.00 and has 1 approver's signature. "
    "Does it need a second approver before it is paid?"
)

started = time.time()
reply = ask([{"role": "user", "content": question}])
seconds = time.time() - started

print(json.dumps(reply, indent=2))  # the whole reply, exactly as it came back
print()
print("The model wrote:", reply["message"]["content"])
print("Tokens in:", reply["prompt_eval_count"])
print("Tokens out:", reply["eval_count"])
print("Seconds:", round(seconds, 1))
