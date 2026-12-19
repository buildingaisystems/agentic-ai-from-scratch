# Lesson 1: one refund, three designs

A $310.00 refund has one approver's signature. Does it need a second one before it is paid?

The answer sits in three small pages in [`pages/`](pages):

- `refund-policy-v7.md` says a second approver is needed above $500.00.
- `refund-policy-v8.md` says above $247.50.
- `policy-register.md` says which version is current. It is version 8.

So the right answer is yes. The lesson is about who gets to choose the steps that lead there.

| Design | Who chooses the steps | Run it |
| --- | --- | --- |
| A reply | Nobody. The model answers from the one page it is handed | `python3 refund.py reply` |
| A workflow | Code. The model only writes the sentence | `python3 refund.py workflow` |
| An agent | The model, one step at a time. Code runs each step and counts | `python3 refund.py agent` |

All of it is in [`refund.py`](refund.py), about 250 lines with no libraries.

## Run it with no model

Every run we made is saved in [`runs/`](runs). Replay one and you see the same steps we saw:

```
python3 refund.py agent --replay runs/qwen2.5-7b/agent-01.jsonl
```

## Run it with a model on your computer

Install [Ollama](https://ollama.com), then:

```
ollama pull llama3.2:3b
python3 refund.py agent --model llama3.2:3b
```

Your result can differ from ours. That is part of the lesson: try `--seed 2`, try another model, and
try `--no-register`, which takes the register page away.

## What happened when we ran it

[`RESULTS.md`](RESULTS.md) has the counts: ten runs of each design on each model. To make the table
again on your computer:

```
python3 run_all.py llama3.2:3b qwen2.5:7b
```

The refund and the policy pages are made up for teaching. The runs are real.
