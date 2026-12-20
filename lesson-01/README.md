# Lesson 1: What is an AI agent?

Two small jobs, each done three ways: as a reply, as a workflow and as an agent.

This is the code from the third sitting of [lesson 1](https://www.youtube.com/watch?v=FQpQSJ2RSgE). The first two sittings need only pen and paper.

A two-page [practice sheet](practice-sheet.pdf) goes with the lesson: the drawing, the five jobs to sort and three questions, with answers on the second page.

## Job 1: one refund check

A $310.00 refund has one approver's signature. Does it need a second one before it is paid?

The answer sits in three small pages in [`pages/`](pages):

- `refund-policy-v7.md` says a second approver is needed above $500.00.
- `refund-policy-v8.md` says above $247.50.
- `policy-register.md` says which version is current. It is version 8.

So the right answer is yes. Every step to it can be written down in advance, so this is a workflow's job. We run it all three ways to see the difference.

| Design | Who chooses the steps | Run it |
| --- | --- | --- |
| A reply | Nobody. The model answers from the one page it is handed | `python3 refund.py reply` |
| A workflow | Code. The model only writes the sentence | `python3 refund.py workflow` |
| An agent | The model, one step at a time. Code runs each step and counts | `python3 refund.py agent` |

All of it is in [`refund.py`](refund.py), under 300 lines with no libraries.

### Run it with no model

Every run we made is saved in [`runs/`](runs). Replay one and you see the same steps we saw:

```
python3 refund.py agent --replay runs/qwen2.5-7b/agent-01.jsonl
```

### Run it with a model on your computer

Install [Ollama](https://ollama.com), then:

```
ollama pull llama3.2:3b
python3 refund.py agent --model llama3.2:3b
```

Your result can differ from ours. That is part of the lesson: try `--seed 2`, try another model, and
try `--no-register`, which takes the register page away.

### What happened when we ran it

[`RESULTS.md`](RESULTS.md) has the counts: ten runs of each design on each model. To make the table
again on your computer:

```
python3 run_all.py llama3.2:3b qwen2.5:7b
```

## Job 2: five refund emails

Five customers write in about a refund. For each email: refund, refuse, or hand it to a person?

The emails are in [`emails/cases/`](emails/cases), the shop's records in [`emails/records.json`](emails/records.json)
and its five rules in [`emails/refund-rules.md`](emails/refund-rules.md).

Two emails are ordinary returns. The other three are a double charge, a lost parcel, and a damaged
item with no order number. What you need to look up depends on what the email says.

The workflow here was written for an ordinary return, on purpose. You could extend it with a branch
for each kind of email, and for these five that would work. The job shows the trade: a workflow
covers the cases somebody wrote steps for, and an agent works the steps out as it goes, with more
model calls and a result that depends on the model.

| Design | Who chooses the steps | Run it |
| --- | --- | --- |
| A reply | Nobody. The model answers from the email and the rules | `python3 emails.py reply email-3` |
| A workflow | Code: the steps somebody wrote for an ordinary return | `python3 emails.py workflow email-3` |
| An agent | The model, one step at a time, with five lookups and a limit of eight model calls | `python3 emails.py agent email-3` |

It is in [`emails.py`](emails.py), under 300 lines. Replay a saved run with no model:

```
python3 emails.py agent email-3 --replay runs-emails/qwen2.5-7b/agent-email-3-01.jsonl
```

[`RESULTS-emails.md`](RESULTS-emails.md) has the counts: ten runs of each design on each email and
each model. To make the table again:

```
python3 run_emails.py llama3.2:3b qwen2.5:7b
```

If your Ollama listens somewhere other than `localhost:11434`, set `OLLAMA_HOST` first.

The refund, the emails, the records and every page are made up for teaching. The runs are real.
