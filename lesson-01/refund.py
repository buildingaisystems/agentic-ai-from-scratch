"""One refund, three designs.

A $310.00 refund has one approver's signature. Does it need a second one?

    python3 refund.py reply       the model answers from the page it is handed
    python3 refund.py workflow    code chooses every step, the model explains
    python3 refund.py agent       the model chooses the next step

Options:
    --model llama3.2:3b           a local model served by Ollama (the default)
    --replay runs/FILE.jsonl      replay a saved run, with no model at all
    --seed 1                      pick the run (the same seed usually repeats it)
    --no-register                 take the policy register away
    --save runs/FILE.jsonl        save every step of this run
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from model import Local, Replay

HERE = Path(__file__).parent
PAGES = HERE / "pages"
REGISTER = "policy-register.md"

QUESTION = (
    "Refund {refund_id} is for ${amount:.2f} and has {approvers_signed} approver's "
    "signature. Does it need a second approver before it is paid?"
)


# ---------------------------------------------------------------- the pages

def list_pages(hidden=()):
    return sorted(p.name for p in PAGES.glob("*.md") if p.name not in hidden)


def read_page(name, hidden=()):
    if name not in list_pages(hidden):
        return None
    return (PAGES / name).read_text()


# ---------------------------------------------------------------- the trace

class Trace:
    """Every step of a run, in order. Printed as it happens, saved if asked."""

    def __init__(self, quiet=False):
        self.events = []
        self.quiet = quiet

    def add(self, kind, **details):
        self.events.append({"step": len(self.events) + 1, "kind": kind, **details})
        if not self.quiet:
            print(f"  {kind:<13} {short(details)}")

    def count(self, kind):
        return sum(1 for event in self.events if event["kind"] == kind)

    def save(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as out:
            for event in self.events:
                out.write(json.dumps(event) + "\n")


def short(details):
    text = json.dumps(details, ensure_ascii=False)
    return text if len(text) <= 150 else text[:147] + "..."


def ask(model, trace, messages, tools=None, schema=None):
    """One call to the model. The request and the reply both go in the trace."""
    trace.add("model_request", messages=len(messages), tools=[t["function"]["name"] for t in tools or []])
    message = model(messages, tools=tools, schema=schema)
    trace.add("model_reply", message=message)
    return message


# ---------------------------------------------------------------- design 1: a reply

ANSWERS = ["yes", "no", "cannot_tell"]  # cannot_tell hands the refund to a person

DECISION = {
    "type": "object",
    "properties": {
        "second_approver_needed": {"type": "string", "enum": ANSWERS},
        "reason": {"type": "string"},
    },
    "required": ["second_approver_needed", "reason"],
}


def reply(model, receipt, trace, hidden=()):
    """The model gets one page and answers. Nothing checks which page it was."""
    page = "refund-policy-v7.md"  # the page the old search index still returns
    trace.add("code_step", did="handed the model one page", page=page)
    message = ask(
        model,
        trace,
        [
            {"role": "system", "content": "Answer the question from the company page. Reply in JSON. "
                                          "second_approver_needed is yes, no or cannot_tell."},
            {"role": "user", "content": QUESTION.format(**receipt) + "\n\nCompany page:\n" + read_page(page)},
        ],
        schema=DECISION,
    )
    try:
        answer = json.loads(message["content"])
        return model_answer(answer["second_approver_needed"], [page], answer.get("reason", ""))
    except (ValueError, KeyError, TypeError):
        return hold("the model's reply could not be read", [page])


# ---------------------------------------------------------------- design 2: a workflow

def workflow(model, receipt, trace, hidden=()):
    """Code chooses every step and makes the decision. The model writes one sentence."""
    register = read_page(REGISTER, hidden)
    trace.add("code_step", did="read the register", found=register is not None)
    if register is None:
        return hold("no register, so the current version cannot be confirmed")

    row = re.search(r"\|\s*Refund policy\s*\|\s*(\d+)\s*\|", register)
    if not row:
        return hold("the register has no row for the refund policy")
    version = int(row.group(1))
    trace.add("code_step", did="found the current version", version=version)

    page = f"refund-policy-v{version}.md"
    policy = read_page(page, hidden)
    if policy is None:
        return hold(f"the register names version {version}, and that page is missing")
    limit = float(re.search(r"more than \$([\d.]+)", policy).group(1))
    trace.add("code_step", did="read the limit", page=page, limit=limit)

    needed = receipt["amount"] > limit and receipt["approvers_signed"] < 2
    trace.add("code_step", did="compared the amount with the limit", amount=receipt["amount"], limit=limit, second_approver_needed=needed)

    message = ask(
        model,
        trace,
        [
            {"role": "system", "content": "Write one plain sentence for a finance clerk. Do not change the decision."},
            {"role": "user", "content": f"Refund {receipt['refund_id']} is ${receipt['amount']:.2f}. Refund policy version {version} "
                                        f"asks for a second approver above ${limit:.2f}. Decision: second approver "
                                        f"{'needed' if needed else 'not needed'}."},
        ],
    )
    return decision(needed, [REGISTER, page], message.get("content", "").strip())


# ---------------------------------------------------------------- design 3: an agent

TOOLS = [
    {"type": "function", "function": {
        "name": "list_pages",
        "description": "List the company pages that can be read.",
        "parameters": {"type": "object", "properties": {}},
    }},
    {"type": "function", "function": {
        "name": "read_page",
        "description": "Read one company page.",
        "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]},
    }},
    {"type": "function", "function": {
        "name": "decide",
        "description": "Give the final decision and end the task. cannot_tell hands the refund to a person.",
        "parameters": {"type": "object", "properties": {
            "second_approver_needed": {"type": "string", "enum": ANSWERS},
            "reason": {"type": "string"},
        }, "required": ["second_approver_needed", "reason"]},
    }},
]

AGENT_BRIEF = (
    "You help a finance team decide whether a refund can be paid. "
    "Look up company pages with the tools. When you have what you need, call decide."
)


def agent(model, receipt, trace, hidden=(), max_calls=6):
    """The model chooses each step. Code runs the step, checks it and counts."""
    messages = [
        {"role": "system", "content": AGENT_BRIEF},
        {"role": "user", "content": QUESTION.format(**receipt)},
    ]
    pages_read = []

    while trace.count("model_request") < max_calls:
        message = ask(model, trace, messages, tools=TOOLS)
        messages.append(message)
        calls = message.get("tool_calls") or []

        if not calls:  # the model wrote text and asked for no tool
            messages.append({"role": "user", "content": "Use a tool. Call decide when you are ready."})
            continue

        for call in calls:
            name = call["function"]["name"]
            args = call["function"].get("arguments") or {}

            if name == "decide" and args.get("second_approver_needed") in ANSWERS:
                return model_answer(args["second_approver_needed"], pages_read, str(args.get("reason", "")))
            if name == "decide":
                result = "second_approver_needed must be yes, no or cannot_tell."
            elif name == "list_pages":
                result = ", ".join(list_pages(hidden))
            elif name == "read_page":
                result = read_page(str(args.get("name", "")), hidden)
                if result is None:
                    result = "No page with that name."
                else:
                    pages_read.append(args["name"])
            else:
                result = f"Not a valid call: {name}."
            trace.add("tool_result", tool=name, args=args, result=result)
            messages.append({"role": "tool", "tool_name": name, "content": result})

    return hold("the agent used all its model calls without deciding", pages_read)


# ---------------------------------------------------------------- outcomes

def decision(second_approver_needed, pages, reason):
    return {"outcome": "decided", "second_approver_needed": second_approver_needed, "pages": pages, "reason": reason}


def hold(why, pages=(), by="code"):
    return {"outcome": "held for a person", "held_by": by, "second_approver_needed": None, "pages": list(pages), "reason": why}


def model_answer(answer, pages, reason):
    """Turn the model's yes, no or cannot_tell into an outcome."""
    if answer == "cannot_tell":
        return hold(reason, pages, by="model")
    return decision(answer == "yes", pages, reason)


DESIGNS = {"reply": reply, "workflow": workflow, "agent": agent}


def run(design, model, hidden=(), quiet=False):
    receipt = json.loads((HERE / "receipt.json").read_text())
    trace = Trace(quiet)
    result = DESIGNS[design](model, receipt, trace, hidden)
    result["model_calls"] = trace.count("model_request")
    trace.add("result", **result)
    return result, trace


def main():
    parser = argparse.ArgumentParser(description="One refund, three designs.")
    parser.add_argument("design", choices=DESIGNS)
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--replay")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--no-register", action="store_true")
    parser.add_argument("--save")
    args = parser.parse_args()

    model = Replay(args.replay) if args.replay else Local(args.model, args.seed)
    hidden = (REGISTER,) if args.no_register else ()
    print(f"{args.design}, model: {model.name}")
    result, trace = run(args.design, model, hidden)

    print()
    if result["outcome"] == "decided":
        print("Second approver needed:", "YES" if result["second_approver_needed"] else "NO")
    else:
        print("Held for a person:", result["reason"])
    print("Pages used:", ", ".join(result["pages"]) or "none")
    print("Model calls:", result["model_calls"])
    if args.save:
        trace.save(args.save)


if __name__ == "__main__":
    main()
