"""Break the agent on purpose.

A scripted stand-in plays the model, so each failure happens the same way
every time and you can watch what your code does. No model is needed.

    python3 break_it.py                  list the failures
    python3 break_it.py unknown_tool     run one
"""

import sys

import agent


def asks(tool_name, **arguments):
    """One reply from the stand-in: a request for one tool."""
    return {"message": {"role": "assistant", "content": "",
                        "tool_calls": [{"function": {"name": tool_name, "arguments": arguments}}]}}


def asks_all(*replies):
    """One reply from the stand-in that asks for several tools at once."""
    calls = [call for reply in replies for call in reply["message"]["tool_calls"]]
    return {"message": {"role": "assistant", "content": "", "tool_calls": calls}}


def writes(text):
    """One reply from the stand-in: only text, no tool request."""
    return {"message": {"role": "assistant", "content": text}}


READ_V8 = asks("read_page", name="refund-policy-v8.md")
READ_V7 = asks("read_page", name="refund-policy-v7.md")
DECIDE = asks("decide", second_approver_needed="yes", reason="$310.00 is more than $247.50.")

FAILURES = {
    "unknown_tool":     [asks("search_web", query="refund policy"), READ_V8, DECIDE],
    "missing_argument": [asks("read_page"), READ_V8, DECIDE],
    "wrong_page_name":  [asks("read_page", name="Refund policy"), READ_V8, DECIDE],
    "tool_fails":       [asks("read_page", name="refund-policy-v8.md"), DECIDE],   # the page is made unreadable below
    "same_request":     [READ_V8, READ_V8, READ_V8, READ_V8, READ_V8, READ_V8],
    "empty_reply":      [writes(""), READ_V8, DECIDE],
    "decides_unread":   [DECIDE, READ_V8, DECIDE],
    "same_breath":      [asks_all(READ_V7, DECIDE), DECIDE],   # asks to read and to decide in one reply
    "says_it_checked":  [writes("I have checked the policy. A second approver is needed.")] * 6,
}


def stand_in(replies):
    replies = list(replies)

    def ask(messages, tools):
        return replies.pop(0) if replies else writes("")
    return ask


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in FAILURES:
        print("Pick one:", ", ".join(FAILURES))
        return
    name = sys.argv[1]
    if name == "tool_fails":
        def broken(name):
            raise OSError("the page could not be opened")
        agent.LOOKUPS["read_page"] = broken

    print(f"stand-in model, failure: {name}")
    result, trace = agent.run(stand_in(FAILURES[name]))
    print()
    if result["outcome"] == "decided":
        print("Second approver needed:", "YES" if result["second_approver_needed"] else "NO")
    else:
        print("Held for a person:", result["reason"])
    print("Pages read:", ", ".join(result["pages"]) or "none")
    print("Model calls:", result["model_calls"])


if __name__ == "__main__":
    main()
