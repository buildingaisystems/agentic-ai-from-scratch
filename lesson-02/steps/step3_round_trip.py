"""Step 3: one round trip.

The model asks for a tool. Your code checks the request, runs the function,
hands the result back and calls the model again.

    python3 steps/step3_round_trip.py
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


def read_page(name):
    return (PAGES / name).read_text()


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

messages = [{"role": "user", "content": question}]

# Call 1: the model asks for a tool.
message = ask(messages, tools=TOOLS)["message"]
messages.append(message)  # keep what the model said, or it forgets it asked

for call in message.get("tool_calls") or []:
    name = call["function"]["name"]
    args = call["function"]["arguments"]
    print("Call 1, the model asks for:", name, args)

    if name == "read_page":             # is this a tool we have?
        result = read_page(args["name"])
        print("Your code ran:", name)
    else:
        result = f"Not a valid tool: {name}."
        print("Your code ran nothing.")

    print("It hands back:", repr(result))
    messages.append({"role": "tool", "tool_name": name, "content": result})

# Call 2: the model sees the result and answers.
message = ask(messages, tools=TOOLS)["message"]
print()
print("Call 2, the model wrote:", message["content"])
