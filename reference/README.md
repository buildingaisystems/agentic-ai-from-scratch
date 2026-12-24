# Rented models, for reference

You do not need anything in this folder to follow the course. Every lesson runs on models on your own computer,
with no account, no key and no bill.

Once, the finished code of lessons 2 and 3 was also run on a model that is rented by the token: `claude-opus-5-5`,
through the Claude API. The point was to see what changes when the model is not on your desk: what it gets right,
how many tokens it uses, and what the bill is. It is one row for reference, not a comparison of models.

No teaching file was changed to call it. (Lesson 3's `run_all.py` learned one thing: to show these saved runs as
extra rows. It never calls the rented model.) The lesson builds its messages and tools as always. `claude_model.py` puts them
in the shape the API expects, sends them, and hands the reply back in the shape the lesson already reads.

## What is here

| File | What it is |
| --- | --- |
| `claude_model.py` | The connection to the API, and the count of the money. About 150 lines |
| `run.py` | Chooses what to run and where to save it |
| `test_claude_model.py` | Checks that need no key and cost nothing |
| `spend.jsonl` | Every call that was made, with its tokens and its cost in dollars |
| `paste-tokens.json` | How many tokens every page of each help centre is, counted by the API |

The runs themselves are saved next to the local ones:

- lesson 2: `../lesson-02/runs/claude-opus-5-5/`
- lesson 3: `../lesson-03/runs/pages-60/claude-opus-5-5/` and the same under `pages-600` and `pages-6000`

Each lesson's `RESULTS.md` has the counts, and what the runs cost.

## Read a run, or play one back, with no account

A saved run is a text file, one step per line. Open one and read it.

A lesson 2 run can be played back through the lesson's own code. No key, no network, no model:

```
cd ../lesson-02
python3 agent.py --replay runs/claude-opus-5-5/guard-seen-01.jsonl
```

## Lessons 4 and 5: one everyday model from each of three companies

Lessons 4 and 5 were also run on `claude-sonnet-5-6`, `gpt-6.2-sol` and `gemini-4-hydrogen`, because these are the
kind of models many people use at work. The lesson code is the same for all of them, and for the free ones.

| File | What it is |
| --- | --- |
| `rented.py` | One connection for the three APIs, and the count of the money |
| `run_rented.py` | Every part of lesson 4 or lesson 5 on one model |
| `run_added.py` | Two parts of lesson 4 that were added after the first count |
| `run_rented_judge.py` | The judges of lesson 5 |
| `test_rented.py` | Checks that need no key and cost nothing |
| `spend/` | Every call, with its tokens and its cost in dollars, one file a model |

All of it together cost $24.81. `python3 run_rented.py spent` adds it up again from the files and calls nothing.

These models take no seed here, so three runs are three tries. How hard each one thinks before it answers was left at
what it does when you do not say. Each maker counts tokens in its own way, so compare tokens within a model, never
between two.

## What is different from the local models

- **No seed.** This API does not take one. Ten runs are ten tries, not ten seeds.
- **Thinking.** The model decides for itself when to think before it answers. That cannot be switched off.
  Thinking is billed as tokens out. Each saved reply says how many of its tokens were thinking.
- **Long prompts.** It reads up to 1,000,000 tokens in one call. Its documentation says a longer prompt gets an
  error, not a silent cut, which is what the local server does. We did not send one to see: the 6,000 pages were
  only counted, with the free token counter.
- **Tokens.** It counts tokens in its own way. The same text is more tokens here than on the local models.
- **Seconds.** They include the trip over the network.

## The money

Every reply comes back with its token counts. `claude_model.py` turns them into dollars with the prices at the top
of the file and writes one line to `spend.jsonl`, before anything else happens. Before a call is sent, it adds up
that file. If the call could take the total past the cap, the call is not sent.

The prices in the file are from the day of the runs. Prices change. Check the price page before you trust a bill.

## To make such runs yourself

You need the SDK (`pip install anthropic`), a key in `ANTHROPIC_API_KEY`, and credit on the account. Lesson 3 also
needs the local server from the lesson, because search by meaning turns each question into numbers on your own
computer.

```
python3 test_claude_model.py    free, no key
python3 run.py check            free: the key works, and how long the pastes are
python3 run.py pilot            a few paid runs of every kind, then a forecast of the whole bill
python3 run.py lesson2
python3 run.py lesson3
python3 run.py spent
```

A run that is saved is never repeated. To run it again, delete its file. Set the cap in `claude_model.py` first.
