"""Checks for claude_model.py that need no key and cost nothing.

    python3 test_claude_model.py

A pretend API hands back fixed replies. The unchanged lesson loops run on top of
it, so this checks the thing that matters: a lesson cannot tell the difference,
a saved run can be written and replayed, and the money is counted.
"""

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

import anthropic

import claude_model

HERE = Path(__file__).parent
ROOT = HERE.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reply(*blocks, stop="end_turn", tokens_in=100, tokens_out=50):
    return anthropic.types.Message.model_validate({
        "id": "msg_test", "type": "message", "role": "assistant", "model": claude_model.MODEL,
        "stop_reason": stop, "stop_sequence": None, "content": list(blocks),
        "usage": {"input_tokens": tokens_in, "output_tokens": tokens_out}})


THINK = {"type": "thinking", "thinking": "", "signature": "signed-by-the-api"}


def use(number, tool, **args):
    return {"type": "tool_use", "id": f"toolu_{number}", "name": tool, "input": args}


class Pretend:
    """Stands in for the client. Keeps every request it was sent."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.requests = []
        self.messages = self

    def create(self, **request):
        self.requests.append(json.loads(json.dumps(request, default=lambda block: block.to_dict())))
        return self.replies.pop(0)


def test_lesson2_loop_and_replay(folder):
    agent = load("lesson2_agent", ROOT / "lesson-02" / "agent.py")
    pretend = Pretend([
        reply(THINK, use(1, "list_pages"), stop="tool_use"),
        reply(THINK, {"type": "text", "text": "Reading two pages."},
              use(2, "read_page", name="refund-policy-v8.md"), use(3, "read_page", name="no-such-page.md"), stop="tool_use"),
        reply({"type": "text", "text": "I think it needs one."}),                  # text, no tool: the loop nudges
        reply(THINK, use(4, "decide", second_approver_needed="yes", reason="over the limit"), stop="tool_use"),
    ])
    ledger = folder / "spend.jsonl"
    ask = claude_model.claude_model("test/lesson2", client=pretend, ledger=ledger)
    result, trace = agent.run(ask, quiet=True)
    assert result["outcome"] == "decided" and result["second_approver_needed"] is True, result
    assert result["model_calls"] == 4 and result["tokens_in"] == 400 and result["tokens_out"] == 200, result

    first, second, third, fourth = pretend.requests
    assert first["system"] == agent.BRIEF and [m["role"] for m in first["messages"]] == ["user"]
    assert "tool_choice" not in first and "temperature" not in first and "thinking" not in first
    assert first["output_config"] == {"effort": "medium"}
    assert [t["name"] for t in first["tools"]] == ["list_pages", "read_page", "decide"]
    assert first["tools"][2]["input_schema"]["additionalProperties"] is False
    assert first["tools"] == fourth["tools"] and first["system"] == fourth["system"]     # never rebuilt differently
    # The model's turn goes back exactly as it came, thinking and signature included.
    assert second["messages"][1] == {"role": "assistant", "content": [THINK, use(1, "list_pages")]}
    assert second["messages"][2]["content"][0]["tool_use_id"] == "toolu_1"
    # Two results of one reply: one user message, in order, each with its own id.
    results = third["messages"][4]["content"]
    assert [r["tool_use_id"] for r in results] == ["toolu_2", "toolu_3"] and len(third["messages"]) == 5
    assert "No page called" in results[1]["content"]
    # After a reply with no tool, the nudge is a plain user message. Earlier messages are untouched.
    assert fourth["messages"][-1] == {"role": "user", "content": "Use a tool. Call decide when you are ready."}
    assert fourth["messages"][:5] == third["messages"]

    path = folder / "run.jsonl"
    trace.save(path)                                    # every step must be plain JSON
    saved = [json.loads(line) for line in open(path)]
    thinking = saved[1]["reply"]["claude"]["content"][0]
    assert "signature" not in thinking and thinking["signature_characters"] == len(THINK["signature"])
    replayed, _ = agent.run(agent.saved_model(path), quiet=True)     # no key, no model
    assert {k: v for k, v in replayed.items() if k != "seconds"} == {k: v for k, v in result.items() if k != "seconds"}

    lines = [json.loads(line) for line in open(ledger)]
    assert len(lines) == 4 and all(line["run"] == "test/lesson2" for line in lines)
    assert abs(claude_model.spent(ledger) - 4 * (100 * 4 + 50 * 20) / 1e6) < 1e-9


def test_lesson3_shapes(folder):
    sys.path.insert(0, str(ROOT / "lesson-03"))
    import agent
    import model
    import rag
    texts = {"returns.md#1": "You can return an item within 30 days.", "fees.md#1": "The fee is $4."}
    search = lambda query, top=5: [("returns.md#1", 0.9), ("fees.md#1", 0.2)]
    answer = {"found": True, "answer": "Within 30 days.", "source": "returns.md#1",
              "line": "You can return an item within 30 days."}

    pretend = Pretend([reply(THINK, {"type": "text", "text": json.dumps(answer)}, tokens_in=400)])     # about 1,100 characters go out
    ask = claude_model.claude_model("test/rag", client=pretend, ledger=folder / "spend3.jsonl")
    result, trace = rag.run(ask, "How long do I have to return an item?", search, texts, quiet=True)
    assert result["answer"] == answer and result["model_calls"] == 1 and result["tokens_in"] == 400, result
    assert (result["prompts_cut"], result["replies_cut"], result["server_errors"]) == (0, 0, 0), result
    sent = pretend.requests[0]
    assert sent["output_config"]["format"] == {"type": "json_schema", "schema": {**rag.SHAPE, "additionalProperties": False}}
    assert "additionalProperties" not in rag.SHAPE and "tools" not in sent           # the lesson's own shape is untouched
    trace.save(folder / "rag.jsonl")

    pretend = Pretend([
        reply(THINK, use(1, "search", query="return an item"), stop="tool_use"),
        reply(THINK, use(2, "answer", **answer), stop="tool_use"),
    ])
    ask = claude_model.claude_model("test/agent", client=pretend, ledger=folder / "spend3.jsonl")
    result, trace = agent.run(ask, "How long do I have to return an item?", agent.BRIEF, agent.TOOLS,
                              agent.lookups(search, texts), quiet=True)
    assert result["answer"] == answer and result["model_calls"] == 2, result
    trace.save(folder / "agent.jsonl")
    assert len(model.saved_replies(folder / "agent.jsonl")) == 2

    cut = Pretend([reply(THINK, stop="max_tokens", tokens_in=400, tokens_out=claude_model.MAX_TOKENS)])
    ask = claude_model.claude_model("test/cut", client=cut, ledger=folder / "spend3.jsonl")
    result, _ = rag.run(ask, "Anything", search, texts, quiet=True)
    assert result["answer"] is None and result["replies_cut"] == 1, result


def test_the_money(folder):
    ledger = folder / "spend-cap.jsonl"
    pretend = Pretend([reply({"type": "text", "text": "ok"}, tokens_in=1_000_000, tokens_out=0)] * 3)
    question = [{"role": "user", "content": "hello"}]
    claude_model.claude_model("test/cap", client=pretend, ledger=ledger, cap=10.10)(question)      # $4.00
    try:        # $4.00 spent. The next call can cost $0.16 at most by the estimate, so it goes out
        claude_model.claude_model("test/cap", client=pretend, ledger=ledger, cap=10.10)(question)  # $8.00
    except claude_model.BudgetReached:
        raise AssertionError("stopped too early")
    try:
        claude_model.claude_model("test/cap", client=pretend, ledger=ledger, cap=10.10)(question)
    except claude_model.BudgetReached:
        pass
    else:
        raise AssertionError("a call went out past the cap")
    assert len(pretend.requests) == 2 and abs(claude_model.spent(ledger) - 8.0) < 1e-9

    refusal = anthropic.types.Message.model_validate({
        "id": "msg_r", "type": "message", "role": "assistant", "model": claude_model.MODEL, "stop_reason": "refusal",
        "stop_sequence": None, "content": [], "usage": {"input_tokens": 10, "output_tokens": 0}})
    try:
        claude_model.claude_model("test/refusal", client=Pretend([refusal]), ledger=ledger, cap=100)(question)
    except claude_model.Refused:
        pass
    else:
        raise AssertionError("a refusal was read as an answer")
    assert len(open(ledger).readlines()) == 3           # the refused call is still written down

    ask = claude_model.claude_model("test/edit", client=Pretend([reply({"type": "text", "text": "a"})] * 2), ledger=ledger, cap=100)
    messages = list(question)
    messages.append(ask(messages)["message"])
    messages[1] = {"role": "assistant", "content": "something else"}       # an edited earlier turn must not be sent
    try:
        ask(messages + [{"role": "user", "content": "and?"}])
    except ValueError:
        pass
    else:
        raise AssertionError("an edited reply was sent back")


def main():
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        for test in (test_lesson2_loop_and_replay, test_lesson3_shapes, test_the_money):
            test(folder)
            print("ok ", test.__name__)


if __name__ == "__main__":
    main()
