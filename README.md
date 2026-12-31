# Agentic AI from Scratch

A free course on building AI agents, from the first idea on paper to a system you would put in
front of real work. Nine lessons. You learn to build an agent, so that you can direct and check the
agents you will work beside.

Based on the book *Agentic AI for Serious Engineers*. From [Building AI Systems](https://www.youtube.com/@BuildingAISys).

This repo is being built lesson by lesson. Each lesson has its own folder with code you can run and
the saved runs behind every number shown in the video.

## Lessons

| # | Lesson | Video | Code |
| --- | --- | --- | --- |
| 1 | What is an AI agent? A reply, a workflow and an agent, on one refund check and on five refund emails | [Watch (57 min)](https://www.youtube.com/watch?v=3ZSdMGGbaEU) | [lesson-01](lesson-01) |
| 2 | Build your first agent from an empty file: a model call, tools, a loop and limits, in plain Python | [Watch (66 min)](https://www.youtube.com/watch?v=dpG2SWeBci0) | [lesson-02](lesson-02) |
| 3 | How an agent finds what it needs: search by words and by meaning, search then write, search as a tool, and what changes at 6,000 pages | [Watch (102 min)](https://www.youtube.com/watch?v=YepIChSa2gQ) | [lesson-03](lesson-03) |
| 4 | What should an agent keep for tomorrow? Notes, forgetting, a job that stops halfway, and forty tools on one desk | [Watch (50 min)](https://www.youtube.com/watch?v=tz4-GSUjYEU) | [lesson-04](lesson-04) |
| 5 | How do you know it works? Read the replies, mark them yourself, then with a program and with a model as the judge | [Watch (44 min)](https://www.youtube.com/watch?v=XpAR3zFNynE) | [lesson-05](lesson-05) |
| 6 | Do you need a second agent? A checker that agrees with a wrong reply, a second look, and two right answers that do not fit | Out 8 January | [lesson-06](lesson-06) |

## Set up once

You need about ten minutes, plus the time to download one 2 GB model. Everything here is free and needs no account
and no key.

Want to read along without a model? Do steps 1 and 2 only. Every lesson has saved runs you can read or replay.

### 1. Python

You need Python 3.9 or newer. Nothing else is installed with pip.

Open a terminal (macOS: Terminal, Windows: PowerShell, Linux: your terminal) and type:

```
python3 --version
```

If it answers with 3.9 or any higher version, you are done. If not, get it from [python.org](https://www.python.org/downloads/).
On Windows, use `py` or `python` wherever these pages say `python3`.

### 2. The course code

On the [course page on GitHub](https://github.com/buildingaisystems/agentic-ai-from-scratch), press **Code**, then
**Download ZIP**, and unzip it. If you use git, clone it instead.

Open the folder of the lesson you are on in an editor that saves plain text, such as VS Code. The editor's own terminal
starts inside that folder, and every command in these pages is run from there.

To code along, make a folder of your own called `mine/` next to the others, and write your files in it. The finished
version of each file is in the lesson's folder, so you can compare.

### 3. A model on your own computer

[Ollama](https://ollama.com/download) is a free program that keeps a model loaded and answers when your code asks.

- macOS: download it and install it like any other app.
- Windows and Linux: the same page shows what to run.

These lessons were run on a Mac. For Windows and Linux, follow Ollama's own page.

Then download the small model the lessons use (2 GB):

```
ollama pull llama3.2:3b
```

Check it:

```
ollama run llama3.2:3b
```

Say hello, wait for an answer, and type `/bye` to leave.

### 4. Extra models, when a lesson asks for them

| Lesson | Command | Size | Why |
| --- | --- | --- | --- |
| 2 | `ollama pull qwen2.5:7b` | 4.7 GB | The same agent on a larger model. Skip it if you have no room, and use the replay |
| 3 | `ollama pull nomic-embed-text` | 274 MB | Turns text into numbers, for search by meaning |

### 5. See that it works

From the `lesson-02` folder. This one needs no model:

```
python3 agent.py --replay runs/qwen2.5-7b/guard-seen-01.jsonl
```

You should see the agent list the pages, read one, and decide.

### How much Python do you need?

The basics. If you can read a function, a list, a dictionary, an `if` and a loop, you are fine.
Not sure? [`lesson-02/steps/warmup.py`](lesson-02/steps/warmup.py) shows all six ideas in about forty lines, on the refund the lesson uses.
Read it, run it with `python3 steps/warmup.py`, and change a number.

### If something goes wrong

- **"connection refused"**: Ollama is not running. Open the app, or run `ollama serve` in a second terminal.
- **"model not found"**: the name after `ollama pull` has to match the name in the file.
- **It is very slow**: the first call loads the model into memory. The next ones are quicker.
- **Your answer differs from ours**: that is normal. Models pick each piece of text with some chance. Compare with the saved output in the lesson's folder.

## Licence

MIT.
