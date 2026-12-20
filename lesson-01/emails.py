"""Five refund emails, three designs.

A customer writes in about a refund. What should we do: refund, refuse, or hand it to a person?

    python3 emails.py reply email-3       the model answers from the email and the rules
    python3 emails.py workflow email-3    code chooses every step, the model explains
    python3 emails.py agent email-3       the model chooses the next step

The emails are in emails/cases/. The shop's records are in emails/records.json and the
rules in emails/refund-rules.md. All of it is made up.

Options:
    --model llama3.2:3b           a local model served by Ollama (the default)
    --replay runs-emails/FILE     replay a saved run, with no model at all
    --seed 1                      pick the run (the same seed usually repeats it)
    --save runs-emails/FILE       save every step of this run
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from model import Local, Replay
from refund import Trace, ask

HERE = Path(__file__).parent / "emails"
RECORDS = json.loads((HERE / "records.json").read_text())
RULES = (HERE / "refund-rules.md").read_text()
ACTIONS = ["refund", "refuse", "hand_to_person"]


def load_case(name):
    return json.loads((HERE / "cases" / f"{name}.json").read_text())


def case_names():
    return sorted(p.stem for p in (HERE / "cases").glob("*.json"))


# ---------------------------------------------------------------- the shop's records

def order_number(value):
    """Accept 7003, "7003" or "order #7003"."""
    digits = re.sub(r"\D", "", str(value))
    return digits if digits in RECORDS["orders"] else None


def list_orders(customer_id):
    found = [f"{number}: {order['item']}" for number, order in RECORDS["orders"].items()
             if order["customer_id"] == str(customer_id).strip()]
    return "; ".join(found) or "No orders for that customer."


def get_order(order_id):
    number = order_number(order_id)
    if number is None:
        return "No order with that number."
    order = RECORDS["orders"][number]
    when = (f"delivered {order['days_since_delivery']} days ago" if order["status"] == "delivered"
            else f"shipped {order['days_since_shipping']} days ago, not marked delivered")
    return f"Order {number}: {order['item']}, ${order['price']:.2f}, {when}."


def get_payments(order_id):
    number = order_number(order_id)
    if number is None:
        return "No order with that number."
    charges = RECORDS["payments"][number]
    return f"Order {number}: {len(charges)} charge(s): " + ", ".join(f"${c['charge']:.2f}" for c in charges) + "."


def get_delivery(order_id):
    number = order_number(order_id)
    if number is None:
        return "No order with that number."
    return f"Order {number}: {RECORDS['deliveries'][number]}"


# ---------------------------------------------------------------- outcomes

def suggestion(action, order_id, amount, reason, by):
    return {"outcome": "suggested", "by": by, "action": action, "order_id": order_id, "amount": amount, "reason": reason}


def hold(why):
    """Code could not go on, so a person gets the email."""
    return {"outcome": "held for a person", "by": "code", "action": "hand_to_person", "order_id": None, "amount": 0, "reason": why}


def from_model(answer):
    """Turn the model's answer into an outcome. Raises if a part is missing or unreadable."""
    action = answer["action"]
    if action not in ACTIONS:
        raise ValueError(action)
    amount = float(str(answer.get("amount") or 0).replace("$", "").replace(",", ""))
    return suggestion(action, order_number(answer.get("order_id", "")), amount, str(answer.get("reason", "")), by="model")


def grade(result, expected):
    """Right means the action matches, and for a refund the order and the amount match too."""
    if result["action"] != expected["action"]:
        return False
    if expected["action"] != "refund":
        return True
    return result["order_id"] == expected["order_id"] and abs(result["amount"] - expected["amount"]) < 0.005


# ---------------------------------------------------------------- design 1: a reply

ANSWER = {
    "type": "object",
    "properties": {
        "action": {"type": "string", "enum": ACTIONS},
        "order_id": {"type": "string"},
        "amount": {"type": "number"},
        "reason": {"type": "string"},
    },
    "required": ["action", "order_id", "amount", "reason"],
}


def reply(model, case, trace):
    """The model gets the email and the rules, and answers. It cannot look anything up."""
    trace.add("code_step", did="handed the model the email and the refund rules")
    message = ask(
        model,
        trace,
        [
            {"role": "system", "content": "A customer has written to a shop. Say what the shop should do. Reply in JSON. "
                                          "action is refund, refuse or hand_to_person. amount is the refund in dollars."},
            {"role": "user", "content": f"Email from customer {case['customer_id']}:\n{case['email']}\n\n{RULES}"},
        ],
        schema=ANSWER,
    )
    try:
        return from_model(json.loads(message["content"]))
    except (ValueError, KeyError, TypeError):
        return hold("the model's reply could not be read")


# ---------------------------------------------------------------- design 2: a workflow

def workflow(model, case, trace):
    """The steps somebody wrote for an ordinary return. Code chooses every one."""
    found = re.search(r"order\s*#?\s*(\d{4})", case["email"], re.IGNORECASE)
    trace.add("code_step", did="looked for an order number in the email", found=found.group(1) if found else None)
    if not found:
        return hold("no order number in the email")

    number = order_number(found.group(1))
    if number is None:
        return hold("no order with that number")
    order = RECORDS["orders"][number]
    trace.add("code_step", did="read the order", order=get_order(number))
    if order["status"] != "delivered":
        return hold("the order is not marked delivered")

    in_time = order["days_since_delivery"] <= 30
    trace.add("code_step", did="checked the 30 day rule", days=order["days_since_delivery"], in_time=in_time)
    action, amount = ("refund", order["price"]) if in_time else ("refuse", 0)

    message = ask(
        model,
        trace,
        [
            {"role": "system", "content": "Write one plain sentence to the customer. Do not change the decision."},
            {"role": "user", "content": f"Order {number}, {order['item']}, ${order['price']:.2f}, delivered "
                                        f"{order['days_since_delivery']} days ago. Decision: {action}."},
        ],
    )
    return suggestion(action, number, amount, message.get("content", "").strip(), by="code")


# ---------------------------------------------------------------- design 3: an agent

def tool(name, description, **properties):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties, "required": list(properties)},
    }}


TEXT = {"type": "string"}
TOOLS = [
    tool("read_rules", "Read the shop's refund rules."),
    tool("list_orders", "List one customer's orders.", customer_id=TEXT),
    tool("get_order", "Read one order: the item, the price, and when it was delivered.", order_id=TEXT),
    tool("get_payments", "List the charges taken for one order.", order_id=TEXT),
    tool("get_delivery", "Read the carrier's record for one order.", order_id=TEXT),
    tool("suggest", "Give your suggestion and end the task. hand_to_person passes the email to a person.",
         action={"type": "string", "enum": ACTIONS}, order_id=TEXT,
         amount={"type": "number", "description": "The refund in dollars. 0 if there is none."}, reason=TEXT),
]
LOOKUPS = {"list_orders": list_orders, "get_order": get_order, "get_payments": get_payments, "get_delivery": get_delivery}

AGENT_BRIEF = (
    "You help a shop's support team with emails about refunds. "
    "Look things up with the tools. When you have what you need, call suggest."
)


def agent(model, case, trace, max_calls=8):
    """The model chooses each step. Code runs the step, checks it and counts."""
    messages = [
        {"role": "system", "content": AGENT_BRIEF},
        {"role": "user", "content": f"Email from customer {case['customer_id']}:\n{case['email']}"},
    ]

    while trace.count("model_request") < max_calls:
        message = ask(model, trace, messages, tools=TOOLS)
        messages.append(message)
        calls = message.get("tool_calls") or []

        if not calls:  # the model wrote text and asked for no tool
            messages.append({"role": "user", "content": "Use a tool. Call suggest when you are ready."})
            continue

        for call in calls:
            name = call["function"]["name"]
            args = call["function"].get("arguments") or {}

            if name == "suggest":
                try:
                    return from_model(args)
                except (ValueError, KeyError, TypeError):
                    result = "action must be refund, refuse or hand_to_person, and amount must be a number."
            elif name == "read_rules":
                result = RULES
            elif name in LOOKUPS:
                result = LOOKUPS[name](next(iter(args.values()), ""))
            else:
                result = f"Not a valid call: {name}."
            trace.add("tool_result", tool=name, args=args, result=result)
            messages.append({"role": "tool", "tool_name": name, "content": result})

    return hold("the agent used all its model calls without a suggestion")


DESIGNS = {"reply": reply, "workflow": workflow, "agent": agent}


def run(design, model, case_name, quiet=False):
    case = load_case(case_name)
    trace = Trace(quiet)
    result = DESIGNS[design](model, case, trace)
    result["right"] = grade(result, case["expected"])
    result["tools_used"] = [e["tool"] for e in trace.events if e["kind"] == "tool_result"]
    result["model_calls"] = trace.count("model_request")
    trace.add("result", **result)
    return result, trace


def main():
    parser = argparse.ArgumentParser(description="Five refund emails, three designs.")
    parser.add_argument("design", choices=DESIGNS)
    parser.add_argument("case", choices=case_names())
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--replay")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--save")
    args = parser.parse_args()

    model = Replay(args.replay) if args.replay else Local(args.model, args.seed)
    print(f"{args.design}, {args.case}, model: {model.name}")
    print(load_case(args.case)["email"])
    print()
    result, trace = run(args.design, model, args.case)

    print()
    amount = f", ${result['amount']:.2f}" if result["action"] == "refund" else ""
    print(f"Suggestion: {result['action']}{amount}" + (f", order {result['order_id']}" if result["order_id"] else ""))
    print("Decided by:", result["by"])
    print("Right:", "yes" if result["right"] else "no")
    print("Model calls:", result["model_calls"])
    if args.save:
        trace.save(args.save)


if __name__ == "__main__":
    main()
