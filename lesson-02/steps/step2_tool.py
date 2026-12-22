"""Step 2: the first tool.

A tool is an ordinary function plus a description the model can read.
This step sends the description and prints what the model asks for.
Nothing runs the tool yet.

    python3 steps/step2_tool.py
"""

import json
import os
import urllib.request
from pathlib import Path

HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
URL = f"http://{HOST}/api/chat"
MODEL = "llama3.2:3b"
PAGES = Path(__file__).parent.parent / "pages"


def ask(messages, tools=None):
    """Send the messages, and the tool descriptions if there are any."""
    body = {"model": MODEL, "messages": messages, "stream": False, "options": {"seed": 1}}
    if tools:
        body["tools"] = tools
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.load(response)


# The tool itself: an ordinary function. Your code runs it, never the model.
def read_page(name):
    return (PAGES / name).read_text()


# What the model is told about it: a name, what it does, what it needs.
TOOLS = [
    {"type": "function", "function": {
        "name": "read_page",
        "description": "Read one company page.",
        "parameters": {
            "type": "object",
            "properties": {"name": {"type": "string"}},
            "required": ["name"],
        },
    }},
]

question = (
    "Refund R-1042 is for $310.00 and has 1 approver's signature. "
    "Does it need a second approver before it is paid? "
    "The current rule is on the page refund-policy-v8.md."
)

reply = ask([{"role": "user", "content": question}], tools=TOOLS)
message = reply["message"]

print(json.dumps(message, indent=2))
print()
print("Text the model wrote:", repr(message["content"]))
for call in message.get("tool_calls") or []:
    print("The model asks for:", call["function"]["name"], call["function"]["arguments"])
print()
print("Did anything run? No. The model only asked.")
