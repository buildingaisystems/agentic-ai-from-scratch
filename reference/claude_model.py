"""A rented model, as one reference row. You do not need this file to follow the course.

Every lesson runs on models on your own computer. Once, the finished code of
lessons 2 and 3 was also run on a model that is paid for by the token, to see
what changes. This file is all that had to be written for that. It takes the
messages and tools a lesson already builds, sends them to the Claude API, and
hands the reply back in the shape the lesson already reads. No teaching file
was changed to call it.

The runs are saved next to the local ones, under runs/ in each lesson, so
you can read every step, and replay the lesson 2 runs, without an account.

To make such runs yourself you need three things: the SDK (pip install
anthropic), a key in ANTHROPIC_API_KEY, and money. Every call is written to
spend.jsonl the moment its reply arrives, and a call is refused before it is
sent if it could take the total past the cap.

What differs from the local models, because the API works that way:

- There is no seed. Two runs of the same question are two tries, not two seeds.
- This model decides for itself when to think before it answers. That cannot
  be switched off, and the thinking is billed as tokens out.
- A prompt that is too long gets an error, by the API's documentation. It is not cut in silence.
"""

import json
import time
from pathlib import Path

import anthropic

HERE = Path(__file__).parent
LEDGER = HERE / "spend.jsonl"

MODEL = "claude-opus-5-5"
EFFORT = "medium"           # how hard the model thinks. medium is what this model does when you do not say
MAX_TOKENS = 8000           # thinking and reply together. A reply that hits this is counted as cut
CONTEXT = 1_000_000         # the most tokens this model reads in one call

# Dollars per million tokens, from the price page on 2026-12-21. Prices change: check before you trust a bill.
PRICE = {"input_tokens": 4.00, "output_tokens": 20.00,
         "cache_creation_input_tokens": 5.00, "cache_read_input_tokens": 0.20}
CAP = 70.00                 # the most this may spend in total, in dollars
MARGIN = 2.00               # stop this far below the cap: a retry can be billed without a reply reaching us


class BudgetReached(Exception):
    """The next call could take the total past the cap. Nothing was sent."""


class Refused(Exception):
    """The model declined to answer. The call is billed and written down, the run is not saved."""


# ---------------------------------------------------------------- the money

def cost(usage):
    """What one reply cost, in dollars."""
    return sum((usage.get(field) or 0) * price for field, price in PRICE.items()) / 1_000_000


def spent(ledger=LEDGER):
    """Dollars spent so far, added up from the file."""
    if not Path(ledger).exists():
        return 0.0
    return sum(json.loads(line)["dollars"] for line in open(ledger) if line.strip())


def write_down(ledger, label, model, usage):
    with open(ledger, "a") as out:
        out.write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M:%S"), "run": label, "model": model,
                              **{field: usage.get(field) or 0 for field in PRICE},
                              "dollars": round(cost(usage), 6)}) + "\n")


# ---------------------------------------------------------------- the two shapes

def claude_tool(tool):
    """A lesson's tool description, in the shape this API expects."""
    function = tool["function"]
    return {"name": function["name"], "description": function["description"],
            "input_schema": {**function["parameters"], "additionalProperties": False}}


def claude_messages(messages, native, returned):
    """A lesson's message list, in the shape this API expects.

    Returns the system text and the messages. The model's own earlier turns
    are sent back exactly as they arrived (native), never rebuilt: its
    thinking is signed, and the signature covers everything before it.
    """
    system, sent, turn, waiting = None, [], 0, []
    for message in messages:
        role = message["role"]
        if role == "system":
            if system is not None or sent:
                raise ValueError("the system message must come first, once")
            system = message["content"]
        elif role == "assistant":
            if turn >= len(returned) or message != returned[turn]:
                raise ValueError("an earlier reply of the model was changed or is not from this run")
            sent.append({"role": "assistant", "content": native[turn]})
            waiting = [block.id for block in native[turn] if block.type == "tool_use"]
            turn += 1
        elif role == "tool":        # every result of one reply goes back in a single message
            if not waiting:
                raise ValueError("a tool result with no tool request before it")
            result = {"type": "tool_result", "tool_use_id": waiting.pop(0), "content": str(message["content"])}
            if sent[-1]["role"] == "user" and isinstance(sent[-1]["content"], list):
                sent[-1]["content"].append(result)
            else:
                sent.append({"role": "user", "content": [result]})
        else:
            sent.append({"role": "user", "content": message["content"]})
    if turn != len(native):
        raise ValueError("the message list has fewer model replies than this run received")
    return system, sent


def saved_block(block):
    """One block of a reply, for the saved run. The signature of a thinking block is left out: it is a long
    code that only the API can read. Its length is kept."""
    block = block.to_dict()
    if "signature" in block:
        block["signature_characters"] = len(block.pop("signature") or "")
    return block


# ---------------------------------------------------------------- the model

def claude_model(label, name=MODEL, effort=EFFORT, max_tokens=MAX_TOKENS, cap=CAP, ledger=LEDGER, client=None):
    """A model behind the Claude API. Returns a function you can call, for one run.

    label names the run in spend.jsonl. Make a new one for every run: it remembers the run's replies.
    """
    client = client or anthropic.Anthropic(max_retries=6, timeout=900)
    native, returned = [], []       # the model's replies in this run: as they arrived, and as the lesson got them

    def ask(messages, tools=None, shape=None):
        system, sent = claude_messages(messages, native, returned)
        request = {"model": name, "max_tokens": max_tokens, "messages": sent, "output_config": {"effort": effort}}
        if system:
            request["system"] = system
        if tools:
            request["tools"] = [claude_tool(tool) for tool in tools]    # the model may ask for one of these
        if shape:                                                       # the reply must be JSON in this shape
            request["output_config"]["format"] = {"type": "json_schema",
                                                  "schema": {**shape, "additionalProperties": False}}

        # The most this call can cost: a token is never shorter than two characters of English,
        # each earlier reply may carry thinking, and the reply may use every token it is allowed.
        characters = len(json.dumps([messages, tools or []]))
        worst = cost({"input_tokens": characters / 2 + 3000 * len(native), "output_tokens": max_tokens})
        so_far = spent(ledger)
        if so_far + worst > cap - MARGIN:
            raise BudgetReached(f"${so_far:.2f} spent. This call could cost ${worst:.2f}, and the cap is ${cap:.2f}.")

        response = client.messages.create(**request)
        usage = response.usage.to_dict()
        write_down(ledger, label, response.model, usage)        # first the money, then everything else
        if response.stop_reason == "refusal":
            raise Refused(f"{label}: the model declined ({response.stop_details})")

        message = {"role": "assistant", "content": "".join(b.text for b in response.content if b.type == "text")}
        calls = [{"function": {"name": b.name, "arguments": b.input}} for b in response.content if b.type == "tool_use"]
        if calls:
            message["tool_calls"] = calls
        native.append(response.content)
        returned.append(message)
        return {
            "model": response.model,
            "message": message,
            "done_reason": "length" if response.stop_reason == "max_tokens" else "stop",
            "prompt_eval_count": sum(usage.get(field) or 0 for field in PRICE if field != "output_tokens"),
            "eval_count": usage.get("output_tokens") or 0,       # thinking included
            "num_ctx": CONTEXT,
            "characters_sent": characters,
            "claude": {"id": response.id, "stop_reason": response.stop_reason, "effort": effort,
                       "max_tokens": max_tokens, "usage": usage, "dollars": round(cost(usage), 6),
                       "content": [saved_block(block) for block in response.content]},
        }
    return ask
