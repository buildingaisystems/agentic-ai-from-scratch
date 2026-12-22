"""Step 4: the loop.

The round trip from step 3, repeated: call the model, run what it asks for,
hand the result back, call again. It ends when the model calls decide.

There is no limit yet. Step 5 adds it.

    python3 steps/step4_loop.py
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


# ---------------------------------------------------------------- the tools

def page_names():
    names = []
    for page in sorted(PAGES.glob("*.md")):
        names.append(page.name)
    return names


def list_pages():
    return ", ".join(page_names())


def read_page(name):
    return (PAGES / name).read_text()


# The three cards. Each has the same shape as the one you typed in step 2.
TEXT = {"type": "string"}
YES_NO = {"type": "string", "enum": ["yes", "no"]}
TOOLS = [
    {"type": "function", "function": {
        "name": "list_pages",
        "description": "List the company pages that can be read.",
        "parameters": {"type": "object", "properties": {}, "required": []},
    }},
    {"type": "function", "function": {
        "name": "read_page",
        "description": "Read one company page.",
        "parameters": {"type": "object", "properties": {"name": TEXT}, "required": ["name"]},
    }},
    {"type": "function", "function": {
        "name": "decide",
        "description": "Give the final decision and end the task.",
        "parameters": {
            "type": "object",
            "properties": {"second_approver_needed": YES_NO, "reason": TEXT},
            "required": ["second_approver_needed", "reason"],
        },
    }},
]

BRIEF = (
    "You help a finance team decide whether a refund can be paid. "
    "Look up company pages with the tools. When you have what you need, call decide."
)

question = (
    "Refund R-1042 is for $310.00 and has 1 approver's signature. "
    "Does it need a second approver before it is paid?"
)

messages = [
    {"role": "system", "content": BRIEF},
    {"role": "user", "content": question},
]

decision = None
while decision is None:
    message = ask(messages, tools=TOOLS)["message"]
    messages.append(message)

    for call in message.get("tool_calls") or []:
        name = call["function"]["name"]
        args = call["function"]["arguments"]
        print("The model asks for:", name, args)

        if name == "decide":
            decision = args
            break
        if name == "list_pages":
            result = list_pages()
        elif name == "read_page":
            result = read_page(args["name"])
        else:
            result = f"Not a valid tool: {name}."

        print("  your code returns:", repr(result))
        messages.append({"role": "tool", "tool_name": name, "content": result})

print()
print("Second approver needed:", decision["second_approver_needed"])
print("Reason:", decision["reason"])
