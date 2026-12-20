"""Talking to a model, and replaying a saved run without one.

Two ways to get a model's reply:

    Local(name)    a model running on this computer through Ollama (free, no key)
    Replay(path)   the replies saved in an earlier run, played back in order

Both are called the same way, so the three designs in refund.py do not care
which one they get.
"""

from __future__ import annotations

import json
import os
import urllib.request

# Ollama listens on localhost:11434 unless you started it with OLLAMA_HOST set.
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
OLLAMA_URL = f"http://{OLLAMA_HOST}/api/chat"


class Local:
    """A model served by Ollama on this computer."""

    def __init__(self, name: str, seed: int = 1):
        self.name = name
        self.seed = seed

    def __call__(self, messages, tools=None, schema=None):
        body = {
            "model": self.name,
            "messages": messages,
            "stream": False,
            "options": {"seed": self.seed, "num_predict": 600},  # a reply longer than this is cut off
        }
        if tools:
            body["tools"] = tools
        if schema:
            body["format"] = schema
        request = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=180) as response:
            return json.load(response)["message"]


class Replay:
    """The model replies from a saved run, in the order they were given."""

    def __init__(self, path: str):
        self.name = "replay"
        self.replies = []
        with open(path) as saved:
            for line in saved:
                event = json.loads(line)
                if event["kind"] == "model_reply":
                    self.replies.append(event["message"])

    def __call__(self, messages, tools=None, schema=None):
        if not self.replies:
            raise SystemExit("The saved run has no more model replies.")
        return self.replies.pop(0)
