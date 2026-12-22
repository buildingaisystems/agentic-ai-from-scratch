# Lesson 2: Build your first agent, from an empty file

The code from [lesson 2](https://www.youtube.com/watch?v=dpG2SWeBci0) of Agentic AI from Scratch.

One refund check, built up in five small files: a model call, a tool, the round trip, the loop, the limits.
Then the finished agent, which also keeps a record of every step.

A $310.00 refund has one approver's signature. Does it need a second one before it is paid?
The answer sits in three small pages in [`pages/`](pages). Version 8 of the refund policy is current, and it says
above $247.50. So the right answer is yes.

The set-up is in the [course README](../README.md#set-up-once), step by step. You need Python 3.9 or newer. Nothing else is installed with pip. Every file here uses only what comes with Python.

A two-page [practice sheet](practice-sheet.pdf) goes with the lesson: the set-up, the files, the two tasks from the end of the video and six questions to check yourself.

## The files, in the order of the lesson

Type each one yourself in a folder called `mine/`, next to `steps/`. The copies in `steps/` are there to compare with.

| Sitting | File | What it adds | Run it |
| --- | --- | --- | --- |
| Optional | [`steps/warmup.py`](steps/warmup.py) | The six Python ideas the lesson uses | `python3 steps/warmup.py` |
| 1 | [`steps/step1_call.py`](steps/step1_call.py) | One call to a model, and the whole reply printed | `python3 steps/step1_call.py` |
| 1 | [`steps/step1_ten_times.py`](steps/step1_ten_times.py) | The same question with ten seeds | `python3 steps/step1_ten_times.py` |
| 1 | [`steps/step2_tool.py`](steps/step2_tool.py) | A tool: a plain function, and a card the model can read | `python3 steps/step2_tool.py` |
| 1 | [`steps/step3_round_trip.py`](steps/step3_round_trip.py) | Your code runs the request and sends the result back | `python3 steps/step3_round_trip.py` |
| 2 | [`steps/step4_loop.py`](steps/step4_loop.py) | Three tools and a loop | `python3 steps/step4_loop.py` |
| 2 | [`steps/step5_limits.py`](steps/step5_limits.py) | A counter, a guard, and a way out to a person | `python3 steps/step5_limits.py` |
| 3 | [`agent.py`](agent.py) | The finished agent: step 5 plus a saved record of every step | `python3 agent.py` |
| 3 | [`break_it.py`](break_it.py) | Nine ways it goes wrong (the lesson walks through six), each run with a stand-in for the model | `python3 break_it.py` |
| 3 | [`run_all.py`](run_all.py) | Ten runs of each setup, counted | `python3 run_all.py llama3.2:3b` |
| 3 | [`plain.py`](plain.py) | The same job with no model at all | `python3 plain.py` |

`inside.py`, `inside_brief.py` and `inside_positions.py` made the measurements for the part of the lesson that goes
inside one request. You do not need them to follow along.

## Run it with no model

What every step printed is saved as text in [`steps/saved-output/`](steps/saved-output) and
[`saved-output/`](saved-output), so you can read along.

The finished agent can also play a saved run back. Your tools really run again. Only the model's replies come from
the file:

```
python3 agent.py --replay runs/qwen2.5-7b/guard-seen-01.jsonl
```

`break_it.py` and `plain.py` never need a model.

## Run it with a model on your computer

Install [Ollama](https://ollama.com), then:

```
ollama pull llama3.2:3b
python3 steps/step1_call.py
```

The lesson uses `llama3.2:3b` (a 2 GB download) for most steps and `qwen2.5:7b` (4.7 GB) near the end:

```
ollama pull qwen2.5:7b
python3 agent.py --model qwen2.5:7b
```

Your result can differ from ours. Try `--seed 2`. Try `--guard off` and `--guard read` to see what each guard
lets through. Save a run of your own with `--save runs/mine.jsonl` and read it.

## What happened when we ran it

[`RESULTS.md`](RESULTS.md) has the counts: four models, three guards, ten seeds each. Every one of those 120 runs is
saved in [`runs/`](runs), so each number can be traced to the steps that produced it.

It also has one more row: the same agent on one rented model, with what those 30 runs cost. That row is for
reference. You need no account for anything in this lesson. See [`../reference/`](../reference).

To count again on your computer (runs that are already saved are not repeated):

```
python3 run_all.py llama3.2:3b qwen2.5:7b
```

## Two tasks before lesson 3

1. In `agent.py`, add a fourth tool called `today` that returns the date. Write its card, and add it to `TOOLS` and to
   `LOOKUPS`. Run the agent and read the record. Did the model call it?
2. Change one sentence in one tool's card. Then run `python3 agent.py --seed 1` up to `--seed 10` and count what moved.
   Run the agent directly for this, because `run_all.py` reuses the runs that are already saved.
