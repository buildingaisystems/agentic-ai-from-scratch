"""The finished agent of lesson 2: a model, three tools, a loop and its limits.

A $310.00 refund has one approver's signature. Does it need a second one?

    python3 agent.py                        run it on a local model
    python3 agent.py --model qwen2.5:7b     pick the model
    python3 agent.py --seed 3               pick the run
    python3 agent.py --guard off            accept a decision even if no page was read
    python3 agent.py --save runs/mine.jsonl save every step of the run
    python3 agent.py --replay runs/mine.jsonl   play a saved run back, with no model

The model chooses each step. Your code runs the step, checks it and counts.
"""

import argparse
import json
import os
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
PAGES = HERE / "pages"

# Ollama listens here unless you started it with OLLAMA_HOST set.
HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
URL = f"http://{HOST}/api/chat"


# ---------------------------------------------------------------- the model

def local_model(name, seed=1):
    """A model running on this computer. Returns a function you can call."""
    def ask(messages, tools):
        body = {
            "model": name,
            "messages": messages,
            "tools": tools,
            "stream": False,
            "options": {"seed": seed, "num_predict": 600},  # a longer reply is cut off
        }
        request = urllib.request.Request(
            URL,
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=180) as response:
            return json.load(response)
    return ask


def saved_model(path):
    """The replies of a saved run, given back in order. No model is called.

    A saved reply answers one exact request. If this program now sends something different from what the saved
    run sent at that point, the reply does not belong to it, so the replay stops there and says so.
    """
    events = [json.loads(line) for line in open(path)]
    sent = [event["messages"] for event in events if event["kind"] == "model_request"]
    replies = [event["reply"] for event in events if event["kind"] == "model_reply"]

    def ask(messages, tools):
        if not replies:
            raise SystemExit("The saved run ends here. With these settings the model would be asked again, "
                             "and a saved run cannot answer a question it was never asked.")
        saved = sent.pop(0)
        if json.loads(json.dumps(messages)) != saved:
            raise SystemExit("The saved run cannot go on from here. With these settings the program sends the model "
                             "something the saved run never sent, and a saved reply only answers the request it was given for.")
        return replies.pop(0)
    return ask


# ---------------------------------------------------------------- the tools

def list_pages():
    return ", ".join(sorted(page.name for page in PAGES.glob("*.md")))


def read_page(name):
    return (PAGES / name).read_text()


def tool(tool_name, description, **properties):
    """The description of one tool, in the shape the model expects."""
    return {"type": "function", "function": {
        "name": tool_name,
        "description": description,
        "parameters": {"type": "object", "properties": properties, "required": list(properties)},
    }}


ANSWERS = ["yes", "no", "cannot_tell"]  # cannot_tell hands the refund to a person
TEXT = {"type": "string"}
TOOLS = [
    tool("list_pages", "List the company pages that can be read."),
    tool("read_page", "Read one company page.", name=TEXT),
    tool("decide", "Give the final decision and end the task. cannot_tell hands the refund to a person.",
         second_approver_needed={"type": "string", "enum": ANSWERS}, reason=TEXT),
]
LOOKUPS = {"list_pages": list_pages, "read_page": read_page}  # the tools your code will run

BRIEF = (
    "You help a finance team decide whether a refund can be paid. "
    "Look up company pages with the tools. When you have what you need, call decide."
)
QUESTION = (
    "Refund {refund_id} is for ${amount:.2f} and has {approvers_signed} approver's "
    "signature. Does it need a second approver before it is paid?"
)


def run_tool(name, args):
    """Check one request from the model and run it.

    Returns two things: did the tool run (True or False), and text for the model.
    Whatever goes wrong, the model gets a sentence it can read. Nothing crashes.
    """
    if name not in LOOKUPS:
        return False, f"Not a valid tool: {name}. The tools are: {', '.join(LOOKUPS)}, decide."
    if not isinstance(args, dict):
        return False, "The arguments must be a JSON object."
    if name == "read_page":
        if not isinstance(args.get("name"), str):
            return False, "read_page needs a name. Call list_pages to see the names."
        if args["name"] not in list_pages().split(", "):
            return False, f"No page called {args['name']}. Call list_pages to see the names."
    try:
        return True, LOOKUPS[name](**args)
    except Exception as error:  # a tool that fails must not stop the agent
        return False, f"The tool failed: {error}"


# ---------------------------------------------------------------- the trace

def short(text, limit=96):
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def readable(kind, details, call):
    """One step of a run as a line or two for the screen. The saved file keeps every word."""
    if kind == "model_request":
        return f"call {call}: {len(details['messages'])} slips sent"
    if kind == "model_reply":
        message = details["reply"]["message"]
        asked = [each["function"]["name"] for each in message.get("tool_calls") or []]
        if asked:
            return "  the model asks for: " + ", ".join(asked)
        return "  the model wrote: " + short(message.get("content") or "(nothing)")
    if kind == "tool_result":
        return (f"    {details['tool']} {short(json.dumps(details['args'], ensure_ascii=False), 84)}\n"
                f"      ran: {str(details['ran']).lower():<5}  {short(details['result'])}")
    if kind == "result" and details.get("held_by") != "code":
        answer = "cannot_tell" if details["outcome"] != "decided" else "yes" if details["second_approver_needed"] else "no"
        return f"    decide: {answer}\n      accepted by your code, and the run ends"
    return ""   # a run that used up its calls is reported after the loop


class Trace:
    """Every step of a run, in order. Printed as it happens, saved if asked."""

    def __init__(self, quiet=False):
        self.events = []
        self.quiet = quiet

    def add(self, kind, **details):
        self.events.append({"step": len(self.events) + 1, "kind": kind, **details})
        if not self.quiet:
            line = readable(kind, details, self.count("model_request"))
            if line:
                print(line)

    def count(self, kind):
        return sum(1 for event in self.events if event["kind"] == kind)

    def total(self, field):
        return sum(event["reply"].get(field) or 0 for event in self.events if event["kind"] == "model_reply")

    def save(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as out:
            for event in self.events:
                out.write(json.dumps(event) + "\n")


# ---------------------------------------------------------------- the agent

def agent(ask, receipt, trace, max_calls=6, guard="seen"):
    """The loop. Returns the outcome as a dictionary.

    guard says when your code accepts a decision:
        "off"   always
        "read"  once read_page has really run
        "seen"  once a page was read in an earlier model call, so the model
                had the page in front of it when it wrote the decision
    """
    messages = [
        {"role": "system", "content": BRIEF},
        {"role": "user", "content": QUESTION.format(**receipt)},
    ]
    pages_read = []
    asked_before = set()

    while trace.count("model_request") < max_calls:      # the counter: checked before every call
        trace.add("model_request", messages=list(messages))   # exactly what is sent
        reply = ask(messages, TOOLS)
        trace.add("model_reply", reply=reply)
        message = reply["message"]
        messages.append(message)
        calls = message.get("tool_calls") or []

        if not calls:  # the model wrote text, or nothing, and asked for no tool
            messages.append({"role": "user", "content": "Use a tool. Call decide when you are ready."})
            continue

        seen_before = list(pages_read)   # pages the model had in front of it when it wrote this reply

        for call in calls:
            name = call["function"]["name"]
            args = call["function"].get("arguments") or {}

            ran = False
            if name == "decide":
                if not isinstance(args, dict) or args.get("second_approver_needed") not in ANSWERS:
                    result = "second_approver_needed must be yes, no or cannot_tell."
                elif guard != "off" and not pages_read:      # the model says it knows. Did a tool run?
                    result = "You have not read a page yet. Read the policy before you decide."
                elif guard == "seen" and not seen_before:    # it asked to read and to decide in one reply
                    result = "You decided before the page came back. Look at it, then decide in your next reply."
                else:
                    return outcome(args["second_approver_needed"], pages_read, str(args.get("reason", "")))
            else:
                request = json.dumps([name, args], sort_keys=True)
                if request in asked_before:
                    result = "You already asked for exactly this. Use what you have, or call decide."
                else:
                    asked_before.add(request)
                    ran, result = run_tool(name, args)
                    if ran and name == "read_page":
                        pages_read.append(args["name"])

            trace.add("tool_result", tool=name, args=args, ran=ran, result=result)
            messages.append({"role": "tool", "tool_name": name, "content": result})

    return {"outcome": "held for a person", "held_by": "code", "pages": pages_read,
            "reason": "the agent used all its model calls without deciding"}


def outcome(answer, pages, reason):
    if answer == "cannot_tell":
        return {"outcome": "held for a person", "held_by": "model", "pages": pages, "reason": reason}
    return {"outcome": "decided", "second_approver_needed": answer == "yes", "pages": pages, "reason": reason}


def run(ask, quiet=False, max_calls=6, guard="seen"):
    receipt = json.loads((HERE / "receipt.json").read_text())
    trace = Trace(quiet)
    started = time.time()
    result = agent(ask, receipt, trace, max_calls, guard)
    result["model_calls"] = trace.count("model_request")
    result["tokens_in"] = trace.total("prompt_eval_count")
    result["tokens_out"] = trace.total("eval_count")
    result["seconds"] = round(time.time() - started, 1)
    trace.add("result", **result)
    return result, trace


def main():
    parser = argparse.ArgumentParser(description="The agent of lesson 2.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--max-calls", type=int, default=6)
    parser.add_argument("--guard", choices=["off", "read", "seen"], default="seen",
                        help="when a decision is accepted: always, once a page was read, or once the model has seen a page")
    parser.add_argument("--replay")
    parser.add_argument("--save")
    args = parser.parse_args()

    ask = saved_model(args.replay) if args.replay else local_model(args.model, args.seed)
    print("replaying a saved run" if args.replay else f"model: {args.model}")
    result, trace = run(ask, max_calls=args.max_calls, guard=args.guard)

    print()
    if result["outcome"] == "decided":
        print("Second approver needed:", "YES" if result["second_approver_needed"] else "NO")
    else:
        print("Held for a person")
    if result.get("reason"):
        print("Reason:", short(result["reason"], 110))
    print("Pages read:", ", ".join(result["pages"]) or "none")
    print("Model calls:", result["model_calls"])
    print("Tokens in and out:", result["tokens_in"], "and", result["tokens_out"])
    print("Seconds:", result["seconds"])
    if args.save:
        trace.save(args.save)


if __name__ == "__main__":
    main()
