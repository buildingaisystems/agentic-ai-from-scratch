"""Checks of rented.py that need no key and cost nothing: python3 test_rented.py"""

import tempfile
import unittest
from pathlib import Path

import rented

TOOL = {"type": "function", "function": {"name": "look", "description": "Look.", "parameters": {"type": "object", "properties": {}, "required": []}}}
SHAPE = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"]}


class Rented(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.sent, self.old = [], (rented.LEDGERS, rented.CAP, rented.post)
        rented.LEDGERS = Path(self.folder.name) / "spend"

    def tearDown(self):
        rented.LEDGERS, rented.CAP, rented.post = self.old
        self.folder.cleanup()

    def answer_with(self, *replies):
        waiting = list(replies)
        rented.post = lambda url, headers, body: self.sent.append(body) or waiting.pop(0)

    def two_steps(self, name):
        """The model asks for the tool, gets a result, and answers."""
        ask, messages = rented.rented_model(name), [{"role": "system", "content": "S"}, {"role": "user", "content": "Q"}]
        first = ask(messages, [TOOL])
        messages += [first["message"], {"role": "tool", "tool_name": "look", "content": "found"}]
        return first, ask(messages, [TOOL])

    def test_gpt_gets_its_own_reply_back_with_the_result(self):
        call = {"type": "function_call", "call_id": "c1", "name": "look", "arguments": "{}"}
        thought = {"type": "reasoning", "id": "r1"}
        self.answer_with({"output": [thought, call], "usage": {"input_tokens": 10, "output_tokens": 5}, "status": "completed"},
                         {"output": [{"type": "message", "content": [{"text": "yes"}]}], "usage": {"input_tokens": 20, "output_tokens": 5}, "status": "completed"})
        import os
        os.environ.setdefault("OPENAI_API_KEY", "none")
        first, last = self.two_steps("gpt-6.2-sol")
        self.assertEqual(first["message"]["tool_calls"], [{"function": {"name": "look", "arguments": {}}}])
        self.assertEqual(self.sent[1]["input"][2:], [thought, call, {"type": "function_call_output", "call_id": "c1", "output": "found"}])
        self.assertEqual(last["message"]["content"], "yes")

    def test_a_second_request_the_lesson_did_not_answer_gets_an_answer(self):
        import os
        os.environ.setdefault("OPENAI_API_KEY", "none")
        calls = [{"type": "function_call", "call_id": number, "name": "look", "arguments": "{}"} for number in ("c1", "c2")]
        usage = {"input_tokens": 1, "output_tokens": 1}
        self.answer_with({"output": calls, "usage": usage, "status": "completed", "id": "r9", "model": "served"}, {"output": [], "usage": usage, "status": "completed"})
        first, _ = self.two_steps("gpt-6.2-sol")
        self.assertEqual([each["call_id"] for each in self.sent[1]["input"] if each.get("type") == "function_call_output"], ["c1", "c2"])
        self.assertEqual(first["rented"], {"id": "r9", "model": "served", "usage": usage})

    def test_claude_thinking_is_only_sent_back_with_the_same_tools(self):
        from types import SimpleNamespace as Part
        parts = [Part(type="thinking"), Part(type="tool_use")]
        seen, old = [], dict(rented.SEND)
        rented.SEND["claude-sonnet-5-6"] = lambda name, turns, tools, shape: seen.append(turns) or ("", [("c1", "look", {})], parts, 1, 1, "tool_use", {})
        try:
            for second in ([TOOL], [TOOL, TOOL]):
                ask, messages = rented.rented_model("claude-sonnet-5-6"), [{"role": "user", "content": "Q"}]
                messages += [ask(messages, [TOOL])["message"], {"role": "tool", "tool_name": "look", "content": "found"}]
                ask(messages, second)
            self.assertEqual(seen[1][1], ("model", parts))
            self.assertEqual(seen[3][1], ("model", parts[1:]))
        finally:
            rented.SEND.update(old)

    def test_gemini_counts_thinking_as_tokens_out(self):
        import os
        os.environ.setdefault("GOOGLE_API_KEY", "none")
        step = {"type": "function_call", "id": "g1", "name": "look", "arguments": {}}
        usage = {"total_input_tokens": 10, "total_output_tokens": 5, "total_thought_tokens": 7}
        self.answer_with({"steps": [step], "usage": usage, "status": "requires_action"},
                         {"steps": [{"type": "model_output", "content": [{"text": "yes"}]}], "usage": usage, "status": "completed"})
        first, last = self.two_steps("gemini-4-hydrogen")
        self.assertEqual(first["eval_count"], 12)
        self.assertEqual(self.sent[1]["input"][1:], [step, {"type": "function_result", "name": "look", "call_id": "g1", "result": [{"type": "text", "text": "found"}]}])
        self.assertEqual(self.sent[0]["system_instruction"], "S")
        self.assertAlmostEqual(rented.spent(), 2 * (10 * 1.5 + 12 * 7.5) / 1e6, places=5)

    def test_a_reply_that_ran_out_of_tokens_is_marked(self):
        self.answer_with({"output": [], "usage": {"input_tokens": 1, "output_tokens": 1}, "status": "incomplete", "incomplete_details": {"reason": "max_output_tokens"}})
        import os
        os.environ.setdefault("OPENAI_API_KEY", "none")
        self.assertEqual(rented.rented_model("gpt-6.2-sol")([{"role": "user", "content": "Q"}])["done_reason"], "length")

    def test_nothing_is_sent_when_the_cap_is_near(self):
        self.answer_with()
        rented.CAP = rented.MARGIN + 0.01
        with self.assertRaises(rented.BudgetReached):
            rented.rented_model("gpt-6.2-sol")([{"role": "user", "content": "Q"}], shape=SHAPE)
        self.assertEqual(self.sent, [])


if __name__ == "__main__":
    unittest.main()
