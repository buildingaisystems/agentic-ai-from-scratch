"""Tests of the agent loop. A scripted stand-in plays the model, so no model is needed.

    python3 test_agent.py

Each test hands the loop a fixed list of replies and checks what your
code did with them: which answers it accepted and which it sent back.
"""

import agent
import model

TEXTS = {
    "returning-an-item.md#3": "Returning an item\nThe items in Schedule C cannot be returned.",
    "schedule-c.md#2": "Schedule C\nSchedule C has these six entries:\n1. Gift cards.",
}
SEARCHES = {"Which items cannot be returned?": "returning-an-item.md#3", "Schedule C": "schedule-c.md#2"}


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


def play(*replies, max_calls=6):
    """Run the loop on scripted replies. Returns the answer and the texts sent back to the model."""
    replies = [{**reply, "num_ctx": 8192, "characters_sent": 0, "prompt_eval_count": 100} for reply in replies]

    def ask(messages, tools):
        return replies.pop(0) if replies else writes("")

    def search(query, top=5):
        return [(SEARCHES[query], 1.0)] if query in SEARCHES else []

    trace = model.Trace(quiet=True)
    answer = agent.agent(ask, "Which items cannot be returned?", agent.BRIEF, agent.TOOLS,
                         agent.lookups(search, TEXTS), trace, max_calls)
    results = [event["result"] for event in trace.events if event["kind"] == "tool_result"]
    return answer, results, trace


SEARCH_1 = asks("search", query="Which items cannot be returned?")
SEARCH_2 = asks("search", query="Schedule C")
GOOD = asks("answer", found=True, answer="Gift cards.", source="schedule-c.md#2", line="1. Gift cards.")
NOT_FOUND = asks("answer", found=False, answer="The help centre does not say.", source="", line="")


def test_two_searches_then_an_answer():
    answer, results, trace = play(SEARCH_1, SEARCH_2, GOOD)
    assert answer == {"found": True, "answer": "Gift cards.", "source": "schedule-c.md#2", "line": "1. Gift cards."}
    assert results[0].startswith("[returning-an-item.md#3]")
    assert trace.count("model_request") == 3


def test_answer_before_looking_is_sent_back():
    answer, results, _ = play(GOOD, SEARCH_2, GOOD)
    assert "not looked at anything yet" in results[0]
    assert answer["source"] == "schedule-c.md#2"        # accepted the second time


def test_not_found_before_looking_is_sent_back():
    answer, results, _ = play(NOT_FOUND, SEARCH_1, NOT_FOUND)
    assert "not looked at anything yet" in results[0]
    assert answer["found"] is False                      # accepted once a search had run


def test_a_source_it_was_never_shown_is_sent_back():
    answer, results, _ = play(SEARCH_1, GOOD)            # cites schedule-c.md#2 after seeing only the other page
    assert "have not been shown" in results[1]
    assert answer is None                                # the replies ran out: no answer


def test_search_and_answer_in_one_reply_is_sent_back():
    answer, results, _ = play(asks_all(SEARCH_2, GOOD), GOOD)
    assert "not looked at anything yet" in results[1]    # the passage had not come back when it answered
    assert answer["source"] == "schedule-c.md#2"


def test_the_same_request_twice():
    _, results, _ = play(SEARCH_1, SEARCH_1, max_calls=2)
    assert "already asked for exactly this" in results[1]


def test_unknown_tool_and_unknown_passage():
    _, results, _ = play(asks("search_web", query="refunds"), asks("read_passage", id="schedule-c.md#9"), max_calls=2)
    assert results[0].startswith("Not a valid tool: search_web")
    assert "no passage has the id schedule-c.md#9" in results[1]


def test_only_text_never_becomes_an_answer():
    answer, _, trace = play(*[writes("It is Schedule C.")] * 6)
    assert answer is None
    assert trace.count("model_request") == 6             # the limit stopped it


def test_an_answer_with_a_field_missing():
    broken = asks("answer", found=True, answer="Gift cards.")
    answer, results, _ = play(SEARCH_2, broken, GOOD)
    assert "four fields" in results[1]
    assert answer is not None


def main():
    tests = [(name, test) for name, test in globals().items() if name.startswith("test_")]
    for name, test in tests:
        test()
        print("ok  ", name)
    print(len(tests), "tests passed")


if __name__ == "__main__":
    main()
