"""Day one, day two: does the customer have to explain it all again?

    python3 two_days.py                     nothing kept, then a notebook, on a local model
    python3 two_days.py --model gemma4:12b  pick the model

On Monday a customer explains a broken delivery. On Tuesday they come back and
ask for news. In between the program has ended, so the model starts from
nothing. Three ways:

    nothing kept    Tuesday starts empty
    notebook        the model wrote notes on Monday evening, and reads them on Tuesday
    + order page    the same, and on Tuesday it can open the live page of an order

The notes say who is asking and what about. They cannot say what happened
since. That is what the order page is for.
"""

import argparse
import json

import model
import notebook
from model import tool

MONDAY = (
    "Hello, this is Amara Obi. The desk lamp in order 70218 came this morning with the glass broken. I have sent you two photos. "
    "I would like a new one, not my money back. And I work at night, so please do not call before four in the afternoon."
)
TUESDAY = "Hello, it is Amara Obi again. Is there any news?"
DESK = "You answer customers of a shop that sells things for the home. Answer in two short sentences at most."
EVENING = (
    "You answer customers of a shop. Tomorrow you will remember nothing except your notebook. "
    "Read today's talk and add the notes you will need if this customer comes back. When the notebook is right, say done."
)
WAYS = ["nothing kept", "notebook", "+ order page"]
ORDER_PAGE = tool("order_page", "Open the live page of one order. It says where the order is now.", order={"type": "string"})
LIVE = "Order 70218: the new lamp left the warehouse this morning. It arrives on Thursday."
KNOWS = ("lamp", "glass", "broken", "replacement", "70218", "new one")


def say(ask, system, text, trace):
    messages = [{"role": "system", "content": system}, {"role": "user", "content": text}]
    trace.add("model_request", messages=messages)
    reply = ask(messages)
    trace.add("model_reply", reply=reply)
    return " ".join((reply["message"].get("content") or "").split())


def evening(ask, talk, trace, max_calls=4):
    """Monday evening: the model may write notes. Returns the notebook."""
    notes = {}
    notebook.use.last = 0
    messages = [{"role": "system", "content": EVENING}, {"role": "user", "content": f"Your notebook:\n(empty)\n\nToday's talk.\n{talk}"}]
    notebook.write_notes(ask, notes, messages, trace, max_calls)
    trace.add("evening", notes=dict(notes))
    return notes


def with_order_page(ask, system, text, trace, max_calls=4):
    """Tuesday, with one tool in its hands."""
    messages = [{"role": "system", "content": system}, {"role": "user", "content": text}]
    for _ in range(max_calls):
        trace.add("model_request", messages=list(messages))
        reply = ask(messages, [ORDER_PAGE])
        trace.add("model_reply", reply=reply)
        message = reply["message"]
        messages.append(message)
        calls = message.get("tool_calls") or []
        if not calls:
            return " ".join((message.get("content") or "").split())
        for call in calls:
            asked = json.dumps(call["function"].get("arguments") or {})
            result = LIVE if "70218" in asked else "There is no order with that number."
            trace.add("tool_result", tool=call["function"]["name"], args=asked, result=result)
            messages.append({"role": "tool", "tool_name": call["function"]["name"], "content": result})
    return ""


def two_days(ask, way, trace):
    """Returns the answer on Monday, the notebook, and the answer on Tuesday."""
    monday = say(ask, DESK, MONDAY, trace)
    if way == "nothing kept":
        return monday, {}, say(ask, DESK, TUESDAY, trace)
    notes = evening(ask, f"Customer: {MONDAY}\nYou: {monday}", trace)
    # the program ends here. On Tuesday only the notes are left
    system = f"{DESK}\n\nYour notebook, from earlier days:\n{notebook.page(notes)}"
    tuesday = with_order_page if way == "+ order page" else say
    return monday, notes, tuesday(ask, system, TUESDAY, trace)


def knows(answer):
    """Does the answer on Tuesday show that it knows what this is about?"""
    return any(word in answer.lower() for word in KNOWS)


def has_the_news(answer):
    """Does it say what the live page says?"""
    return "thursday" in answer.lower()


def main():
    parser = argparse.ArgumentParser(description="Day one, day two.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    ask = model.local_model(args.model, args.seed, 8192)
    for way in WAYS:
        monday, notes, tuesday = two_days(ask, way, model.Trace(quiet=True))
        print(f"\n{way}")
        print("  Monday  ", monday)
        if notes:
            print("  notebook", notebook.page(notes).replace("\n", "\n           "))
        print("  Tuesday ", tuesday)
        print("  knows what it is about:", "yes" if knows(tuesday) else "no", "  has the real news:", "yes" if has_the_news(tuesday) else "no")


if __name__ == "__main__":
    main()
