"""The model call and the trace, shared by every file in this lesson.

It is lesson 2's call with one thing added: the context length.

A local model reads at most num_ctx tokens. If you send more, this server
does not complain. It drops the start of your prompt and answers from
what is left. So every call sets num_ctx by hand, and every reply is
checked: did the server count about as many tokens as we sent?

    python3 model.py      send a prompt that is too long, on purpose, and watch the check
"""

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

# Ollama listens here unless you started it with OLLAMA_HOST set.
HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
URL = f"http://{HOST}/api/chat"


def local_model(name, seed=1, num_ctx=8192, timeout=600):
    """A model running on this computer. Returns a function you can call.

    num_ctx is the context length: the most tokens the model reads in one call.
    Ask for about twice what you plan to send.
    """
    def ask(messages, tools=None, shape=None):
        body = {
            "model": name,
            "messages": messages,
            "stream": False,
            "think": False,     # some models can think out loud before they answer. Off: it takes ten times as long
            "options": {"seed": seed, "num_ctx": num_ctx, "num_predict": 1000},  # a longer reply is cut off
        }
        if tools:
            body["tools"] = tools       # the model may ask for one of these
        if shape:
            body["format"] = shape      # the reply must be JSON in this shape
        request = urllib.request.Request(
            URL,
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                reply = json.load(response)
        except urllib.error.HTTPError as error:
            if error.code != 500:
                raise
            # The model wrote something the server could not read, often a broken
            # tool request. For the loop that is an empty reply. It is counted.
            reply = {"message": {"role": "assistant", "content": ""}, "error": error.read().decode()[:300]}
        reply["num_ctx"] = num_ctx
        reply["characters_sent"] = len(json.dumps([messages, tools or []]))
        return reply
    return ask


def prompt_cut(reply):
    """True if the server probably dropped part of the prompt.

    Two signs. The server counted half the context length or more: that is
    where a cut prompt lands on this server. Or it counted far fewer tokens
    than the text we sent can be: a token is about 4 characters, never 8.
    """
    counted = reply.get("prompt_eval_count") or 0
    return counted >= reply["num_ctx"] / 2 or counted < reply["characters_sent"] / 8


def reply_cut(reply):
    """True if the model ran out of tokens before it finished writing."""
    return reply.get("done_reason") == "length"


def saved_replies(path):
    """The model replies of a saved run."""
    return [event["reply"] for event in map(json.loads, open(path)) if event["kind"] == "model_reply"]


def tool(tool_name, description, **properties):
    """The description of one tool, in the shape the model expects."""
    return {"type": "function", "function": {
        "name": tool_name,
        "description": description,
        "parameters": {"type": "object", "properties": properties, "required": list(properties)},
    }}


class Trace:
    """Every step of a run, in order. Printed as it happens, saved if asked."""

    def __init__(self, quiet=False):
        self.events = []
        self.quiet = quiet

    def add(self, kind, **details):
        self.events.append({"step": len(self.events) + 1, "kind": kind, **details})
        if not self.quiet:
            text = json.dumps(details, ensure_ascii=False)
            print(f"  {kind:<13} {text if len(text) <= 140 else text[:137] + '...'}")

    def replies(self):
        return [event["reply"] for event in self.events if event["kind"] == "model_reply"]

    def count(self, kind):
        return sum(1 for event in self.events if event["kind"] == kind)

    def total(self, field):
        return sum(reply.get(field) or 0 for reply in self.replies())

    def counts(self):
        """What a run cost, and whether any call was cut."""
        return {
            "model_calls": self.count("model_request"),
            "tokens_in": self.total("prompt_eval_count"),
            "tokens_out": self.total("eval_count"),
            "prompts_cut": sum(1 for reply in self.replies() if prompt_cut(reply)),
            "replies_cut": sum(1 for reply in self.replies() if reply_cut(reply)),
            "server_errors": sum(1 for reply in self.replies() if "error" in reply),
        }

    def save(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as out:
            for event in self.events:
                out.write(json.dumps(event) + "\n")


def main():
    filler = "The fee for a parcel is listed on the page. " * 400     # about 4,400 tokens
    prompt = "The code word is heron. " + filler + "What is the code word? Answer with one word."
    print("the prompt has", len(prompt), "characters")
    for num_ctx in (2048, 4096, 16384):
        reply = local_model("llama3.2:3b", num_ctx=num_ctx)([{"role": "user", "content": prompt}])
        print(f"num_ctx {num_ctx:>6}: the server counted {reply['prompt_eval_count']:>5} tokens,"
              f" answered {reply['message']['content'].strip()!r}, prompt cut: {prompt_cut(reply)}")


if __name__ == "__main__":
    main()
