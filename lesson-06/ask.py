"""One prompt in, one reply out. Every file of this lesson talks to a model through ask().

Without any setting it uses the small free model on your own computer (Ollama, see the course README).
If you already pay for a command line app, AI_APP can send the prompt there instead:

    AI_APP=claude python3 second_look.py        also: codex, agy

Each prompt goes to a new, empty conversation. That is the point of the lesson: an agent knows
what is in its prompt, and nothing else.
"""
import json, os, subprocess, tempfile, urllib.error, urllib.request

MODEL = os.environ.get("MODEL", "llama3.2:3b")
HOST = os.environ.get("OLLAMA_HOST", "localhost:11434")
APPS = {
    "claude": ["claude", "-p", "--tools", "", "--system-prompt", "You are a helpful assistant."],
    "codex": ["codex", "exec", "--ephemeral", "--skip-git-repo-check", "-s", "read-only", "-"],
    "agy": ["agy", "--sandbox", "--print"],
}


def ask(prompt):
    app = os.environ.get("AI_APP", "local")
    if app == "local":
        return ask_local(prompt)
    if app not in APPS:
        raise SystemExit(f"AI_APP is {app!r}. It can be: local, {', '.join(APPS)}")
    command = APPS[app] + ([prompt] if app == "agy" else [])
    with tempfile.TemporaryDirectory() as empty:                # an empty folder: it sees the prompt and nothing else
        done = subprocess.run(command, input="" if app == "agy" else prompt, capture_output=True, text=True, cwd=empty)
    if done.returncode or not done.stdout.strip():
        raise SystemExit(f"{app} gave no reply: {done.stderr[-300:]}")
    return done.stdout.strip()


def ask_local(prompt):
    body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}], "stream": False,
            "options": {"num_ctx": 8192, "num_predict": 1000}}
    request = urllib.request.Request(f"http://{HOST}/api/chat", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=600) as response:
            return json.load(response)["message"]["content"].strip()
    except urllib.error.HTTPError as error:
        raise SystemExit(f"Ollama said no: {error.read().decode()[:200]}")
    except urllib.error.URLError:
        raise SystemExit("Ollama is not running. Open the app, or read the saved runs: python3 read_run.py")
