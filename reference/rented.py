"""Three models people know, for lessons 4 and 5. You do not need this file to follow the course.

The lessons run on models on your own computer, for free. The same code was
also run on one everyday model from each of three companies. This file sends a
lesson's messages and tools to them and hands the reply back in the shape the
lesson already reads. No teaching file was changed for it.

It needs a key for each company in ANTHROPIC_API_KEY, OPENAI_API_KEY and
GOOGLE_API_KEY, the SDK for Claude (pip install anthropic), and money. Every
call is written to spend/<model>.jsonl the moment its reply arrives. A call is
refused before it is sent if it could take the total of all three past the cap.

These models take no seed here: three runs are three tries. How hard they
think is left at what each does when you do not say. Thinking is billed as
tokens out.
"""

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
LEDGERS = HERE / "spend"

# Dollars per million tokens, in and out, from the three price pages on 2026-12-23. Prices change.
PRICE = {"claude-sonnet-5-6": (2.00, 10.00), "gpt-6.2-sol": (2.00, 10.00), "gemini-4-hydrogen": (1.50, 7.50)}
CAP = 40.00             # the most all runs of lessons 4 and 5 may spend together, in dollars
MARGIN = 2.00           # stop this far below it: three programs run at once
MAX_TOKENS = 4000       # thinking and reply together
CONTEXT = 1_000_000


class BudgetReached(Exception):
    """The next call could take the total past the cap. Nothing was sent."""


def spent():
    return sum(json.loads(line)["dollars"] for path in LEDGERS.glob("*.jsonl") for line in path.read_text().splitlines())


def cost(name, tokens_in, tokens_out):
    """Every token in at the full price. The bill can only be lower: some are billed as cached."""
    price_in, price_out = PRICE[name]
    return (tokens_in * price_in + tokens_out * price_out) / 1_000_000


def post(url, headers, body, tries=6):
    for attempt in range(tries):
        request = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **headers})
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            text = error.read().decode()[:400]
            if error.code not in (408, 409, 429, 500, 502, 503, 504, 529) or attempt == tries - 1:
                raise RuntimeError(f"{error.code} from {url.split('/')[2]}: {text}") from None
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
        time.sleep(2 ** attempt)


# ---------------------------------------------------------------- one function for each company
# Each takes the lesson's messages, where an earlier reply of the model carries its own original parts, and returns
# (text, calls, original parts, tokens in, tokens out, why it stopped, and what the company sent about the reply)

def claude(name, turns, tools, shape):
    import anthropic
    global _claude
    _claude = globals().get("_claude") or anthropic.Anthropic(max_retries=6, timeout=300)
    system, sent = None, []
    for kind, value in turns:
        if kind == "system":
            system = value
        elif kind == "model":
            sent.append({"role": "assistant", "content": value})
        elif kind == "result":          # every result of one reply goes back in a single message
            part = {"type": "tool_result", "tool_use_id": value[0], "content": value[2]}
            if sent[-1]["role"] == "user" and isinstance(sent[-1]["content"], list):
                sent[-1]["content"].append(part)
            else:
                sent.append({"role": "user", "content": [part]})
        else:
            sent.append({"role": "user", "content": value})
    request = {"model": name, "max_tokens": MAX_TOKENS, "messages": sent}
    if system:
        request["system"] = system
    if tools:
        request["tools"] = [{"name": each["name"], "description": each["description"], "input_schema": each["parameters"]} for each in tools]
    if shape:
        request["output_config"] = {"format": {"type": "json_schema", "schema": {**shape, "additionalProperties": False}}}
    reply = _claude.messages.create(**request)
    usage = reply.usage
    tokens_in = usage.input_tokens + (usage.cache_creation_input_tokens or 0) + (usage.cache_read_input_tokens or 0)
    text = "".join(block.text for block in reply.content if block.type == "text")
    calls = [(block.id, block.name, block.input) for block in reply.content if block.type == "tool_use"]
    if not reply.content:
        reply.content = [{"type": "text", "text": "(nothing)"}]
    return text, calls, reply.content, tokens_in, usage.output_tokens, reply.stop_reason, {"id": reply.id, "model": reply.model, "usage": usage.to_dict()}


def gpt(name, turns, tools, shape):
    sent = []
    for kind, value in turns:
        if kind == "model":
            sent += value
        elif kind == "result":
            sent.append({"type": "function_call_output", "call_id": value[0], "output": value[2]})
        else:
            sent.append({"role": "developer" if kind == "system" else "user", "content": value})
    body = {"model": name, "input": sent, "max_output_tokens": MAX_TOKENS}
    if tools:
        body["tools"] = [{"type": "function", "strict": False, **each} for each in tools]
    if shape:
        body["text"] = {"format": {"type": "json_schema", "name": "answer", "strict": True, "schema": {**shape, "additionalProperties": False}}}
    reply = post("https://api.openai.com/v1/responses", {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]}, body)
    text = "".join(part.get("text", "") for item in reply["output"] if item["type"] == "message" for part in item["content"])
    calls = [(item["call_id"], item["name"], json.loads(item["arguments"] or "{}")) for item in reply["output"] if item["type"] == "function_call"]
    usage = reply["usage"]
    return text, calls, reply["output"], usage["input_tokens"], usage["output_tokens"], (reply.get("incomplete_details") or {}).get("reason") or reply.get("status"), {key: reply.get(key) for key in ("id", "model", "usage")}


def gemini(name, turns, tools, shape):
    system, sent = None, []
    for kind, value in turns:
        if kind == "system":
            system = value
        elif kind == "model":
            sent += value
        elif kind == "result":
            sent.append({"type": "function_result", "name": value[1], "call_id": value[0], "result": [{"type": "text", "text": value[2]}]})
        else:
            sent.append({"type": "user_input", "content": value})
    body = {"model": name, "store": False, "input": sent, "generation_config": {"max_output_tokens": MAX_TOKENS}}
    if system:
        body["system_instruction"] = system
    if tools:
        body["tools"] = [{"type": "function", **each} for each in tools]
    if shape:
        body["response_format"] = {"type": "text", "mime_type": "application/json", "schema": shape}
    reply = post("https://generativelanguage.googleapis.com/v1beta/interactions", {"x-goog-api-key": os.environ["GOOGLE_API_KEY"]}, body)
    steps = reply.get("steps") or []
    text = "".join(part.get("text", "") for step in steps if step["type"] == "model_output" for part in step.get("content") or [])
    calls = [(step["id"], step["name"], step.get("arguments") or {}) for step in steps if step["type"] == "function_call"]
    usage = reply["usage"]
    return (text, calls, steps, usage.get("total_input_tokens") or 0,
            (usage.get("total_output_tokens") or 0) + (usage.get("total_thought_tokens") or 0), reply.get("status"), {key: reply.get(key) for key in ("id", "model", "usage")})


SEND = {"claude-sonnet-5-6": claude, "gpt-6.2-sol": gpt, "gemini-4-hydrogen": gemini}


def rented_model(name, seed=None, num_ctx=None, timeout=None):
    """Takes the place of model.local_model. seed and num_ctx are accepted and not used."""
    originals = {}      # an earlier reply, by the message the lesson holds: its original parts,
                        # the id and name of each call, and the tools it was shown

    def ask(messages, tools=None, shape=None):
        turns, waiting = [], []
        plain = [each["function"] for each in tools or []]

        def leave_none_open():
            """A lesson may act on the first of several tool requests. These companies want an answer to each."""
            while waiting:
                turns.append(("result", (*waiting.pop(0), "This request was not carried out.")))

        for message in messages:
            if message["role"] != "tool":
                leave_none_open()
            if message["role"] == "assistant":
                held, parts, ids, had = originals[id(message)]
                assert held is message
                if had != plain and name.startswith("claude"):
                    # Claude's thinking is tied to the tools it was shown. With other tools the API refuses it.
                    parts = [part for part in parts if part.type not in ("thinking", "redacted_thinking")]
                turns.append(("model", parts))
                waiting += ids
            elif message["role"] == "tool":
                turns.append(("result", (*waiting.pop(0), str(message["content"]))))
            else:
                turns.append((message["role"], message["content"]))
        leave_none_open()
        characters = len(json.dumps([messages, plain]))
        worst, so_far = cost(name, characters / 2, MAX_TOKENS), spent()
        if so_far + worst > CAP - MARGIN:
            raise BudgetReached(f"${so_far:.2f} spent of ${CAP:.2f}. The next call could cost ${worst:.2f}.")

        text, calls, parts, tokens_in, tokens_out, stopped, about = SEND[name](name, turns, plain, shape)
        LEDGERS.mkdir(exist_ok=True)
        with open(LEDGERS / f"{name}.jsonl", "a") as out:
            out.write(json.dumps({"time": time.strftime("%H:%M:%S"), "tokens_in": tokens_in, "tokens_out": tokens_out,
                                  "dollars": round(cost(name, tokens_in, tokens_out), 6)}) + "\n")
        message = {"role": "assistant", "content": text}
        if calls:
            message["tool_calls"] = [{"function": {"name": called, "arguments": args}} for _, called, args in calls]
        originals[id(message)] = (message, parts, [(number, called) for number, called, _ in calls], plain)
        return {"model": name, "message": message, "done_reason": "length" if stopped in ("max_tokens", "max_output_tokens", "incomplete") else "stop", "stopped": stopped, "rented": about, "prompt_eval_count": tokens_in,
                "eval_count": tokens_out, "num_ctx": CONTEXT, "characters_sent": characters}
    return ask
