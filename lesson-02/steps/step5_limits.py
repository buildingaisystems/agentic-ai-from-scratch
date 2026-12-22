"""Step 5: the counter and the limits.

Step 4's loop, with three things your code now refuses to leave to the model:

    1. no decision before a page has really been read
    2. a limit on model calls, checked before every call
    3. a way out to a person: the model may say cannot_tell, and the code
       hands the refund over when the calls run out

    python3 steps/step5_limits.py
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
ANSWER = {"type": "string", "enum": ["yes", "no", "cannot_tell"]}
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
        "description": "Give the final decision and end the task. cannot_tell hands the refund to a person.",
        "parameters": {
            "type": "object",
            "properties": {"second_approver_needed": ANSWER, "reason": TEXT},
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

MAX_CALLS = 6
model_calls = 0
pages_read = []
decision = None

while decision is None and model_calls < MAX_CALLS:     # 2. the counter
    model_calls = model_calls + 1
    message = ask(messages, tools=TOOLS)["message"]
    messages.append(message)
    calls = message.get("tool_calls") or []

    if not calls:  # the model wrote text and asked for no tool
        print("The model wrote text and asked for nothing.")
        messages.append({"role": "user", "content": "Use a tool. Call decide when you are ready."})

    for call in calls:
        name = call["function"]["name"]
        args = call["function"]["arguments"]
        print("The model asks for:", name, args)

        if name == "decide" and not pages_read:          # 1. did a tool actually run?
            result = "You have not read a page yet. Read the policy before you decide."
        elif name == "decide":
            decision = args
            break
        elif name == "list_pages":
            result = list_pages()
        elif name == "read_page" and args.get("name") in page_names():
            result = read_page(args["name"])
            pages_read.append(args["name"])
        elif name == "read_page":
            result = f"No page called {args.get('name')}. Call list_pages to see the names."
        else:
            result = f"Not a valid tool: {name}."

        print("  your code returns:", repr(result))
        messages.append({"role": "tool", "tool_name": name, "content": result})

print()
if decision is None:                                      # 3. the way out to a person
    print("Held for a person: the agent used all its model calls without deciding.")
elif decision["second_approver_needed"] == "cannot_tell":
    print("Held for a person:", decision["reason"])
else:
    print("Second approver needed:", decision["second_approver_needed"])
    print("Reason:", decision["reason"])
print("Pages read:", ", ".join(pages_read) or "none")
print("Model calls:", model_calls)
