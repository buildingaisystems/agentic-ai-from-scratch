# What happened

One refund: $310.00, one approver's signature. The current policy (version 8) asks for a second approver above
$247.50, so the right answer is yes. The old policy (version 7) says $500.00.

One run is a story, not a result. So every setup was run ten times, with seeds 1 to 10, and counted. The saved steps
of every run are in `runs/`, one file per run, so each number below can be traced to the steps behind it.

## The finished agent: four models, three guards

The guard decides when your code accepts the model's decision:

- `off`: always.
- `read`: once a page has been read.
- `seen`: only if a page was read in an earlier model call, so the model had the page in front of it when it decided.

The model can answer yes, no or cannot_tell. cannot_tell hands the refund to a person. "Code stopped it" means the
agent used all six model calls without a decision the guard accepted, and the refund was held for a person.

| Model | Guard | Runs | Said yes | Said no | Model said it cannot tell | Code stopped it | Read no page | Read the current policy | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | off | 10 | 4 | 6 | 0 | 0 | 10 | 0 | 1.0 | 322 | 32 | 0.4 |
| llama3.2:3b | read | 10 | 2 | 0 | 0 | 8 | 7 | 1 | 5.8 | 2476 | 338 | 3.7 |
| llama3.2:3b | seen | 10 | 0 | 0 | 0 | 10 | 7 | 1 | 6.0 | 2603 | 354 | 4.5 |
| qwen2.5:7b | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1077 | 96 | 2.3 |
| qwen2.5:7b | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1077 | 96 | 2.3 |
| qwen2.5:7b | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1077 | 96 | 2.3 |
| gemma4:12b | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.1 | 1178 | 388 | 13.2 |
| gemma4:12b | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.1 | 1192 | 373 | 11.2 |
| gemma4:12b | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.1 | 1150 | 376 | 12.9 |
| qwen3.8:27b | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1897 | 488 | 20.7 |
| qwen3.8:27b | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1875 | 462 | 18.9 |
| qwen3.8:27b | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1893 | 469 | 18.6 |

Models (the runner's name and the first 12 characters of its digest), runner version 0.40.21:

- `llama3.2:3b` a80c4f17acd5
- `qwen2.5:7b` 845dbda0ea48
- `gemma4:12b` c7597fc90b86
- `qwen3.8:27b` 47951e4a6661

Calls and tokens are averages over the ten runs. Seconds are the middle run of ten, on one Mac with other work
running. Read them as "about".

## What to notice

- **The small model never earned a yes.** With no guard it answered at once, ten times, without reading any page:
  four yes, six no. With the `read` guard no wrong answer got out, and two runs said yes (seeds 9 and 10). With the
  `seen` guard all ten were held for a person.
- **Those two yes runs are why the `seen` guard exists.** In both, the model asked to read a page and gave its
  decision in the same reply. The decision was written before the page came back. Seed 10 read the old policy, version
  7, and still said yes. Play one back:
  `python3 agent.py --replay runs/llama3.2-3b/guard-read-09.jsonl --guard read`
- **The middle model did the job in three calls, ten times out of ten**, under every guard: list the pages, read
  version 8, decide. The stricter guard changed nothing for it in these runs.
- **The two larger models did no better on this job and cost more.** They also got ten of ten, in about three calls,
  with about four to five times the tokens out and about five to eight times the seconds. That is a finding about this refund, not
  about the models. On a harder job the order could change.
- **Reading a page is not the same as reading the right page.** In the run the lesson follows (the middle model, seed 1) the model picked version 8
  from the file names. It never opened the register, the one page that says which version is current. Lesson 3 starts there.

## One rented model, for reference

Everything above ran on one computer and cost nothing but time. For comparison, the finished agent was also run on a
model that is rented by the token: `claude-opus-5-5`, through its API. `agent.py` was not changed. The file that
connects the two, and the record of every call with what it cost, are in [`../reference/`](../reference). You need no
account to read these runs or to play them back.

| Model | Guard | Runs | Said yes | Said no | Model said it cannot tell | Code stopped it | Read no page | Read the current policy | Read the register | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) | Dollars per run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-opus-5-5 | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 10 | 3.0 | 2475 | 357 | 4.2 | 0.0170 |
| claude-opus-5-5 | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 10 | 3.0 | 2475 | 360 | 4.0 | 0.0171 |
| claude-opus-5-5 | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 10 | 3.0 | 2475 | 359 | 4.0 | 0.0171 |

The 30 runs cost $0.51 in all. The price on the day was $4.00 for a million tokens in and $20.00 for a million tokens
out. This table is written by `../reference/run.py table2` from the saved runs.

- **Ten of ten under every guard, in three calls.** List the pages, read them, decide yes.
- **It opened the register in every run.** In its second reply it asked for all three pages at once: the register and
  both versions of the policy. The middle local model picked version 8 from its file name in all 30 runs and never
  opened the register. The largest local model opened the register every time too. Reading three pages where the
  middle model read one is one reason the tokens in are higher here.
- **A run cost about 1.7 cents.** A thousand refunds like this one would be about $17. The local runs cost no money.
  Whether $17 is cheap depends on what a wrong refund costs you, and on how many refunds you have.
- **Three things are not the same as in the first table.** This API takes no seed, so these are ten tries, not ten
  seeds. The model decides for itself when to think before it answers. That cannot be switched off, and thinking is
  billed as tokens out. In these 30 runs it did not think at all. And it counts tokens in its own way, so do not
  compare its token columns with a local model's digit for digit. Its seconds include the trip over the network.

Play one back, with no account and no network:
`python3 agent.py --replay runs/claude-opus-5-5/guard-seen-01.jsonl`

## The step files, ten seeds each

These are the counts from the files you type in sitting 2, on `llama3.2:3b` unless it says otherwise. The runs are in
`runs/` under the names shown.

| File | What happened in ten runs | Saved as |
| --- | --- | --- |
| `steps/step1_ten_times.py` (the bare question, no tools) | 7 replies begin "I can't", 3 answer from what is usual, none mentions $247.50 | `step1-ten-times.jsonl` |
| `steps/step2_tool.py` (the question names the page) | asked for `read_page` with `refund-policy-v8.md`: 10 of 10 | `step2_tool-ten-seeds.jsonl` |
| `steps/step4_loop.py` (the loop, no guard) | decided at once and read no page: 10 of 10. Said no: 8. Said yes: 2 | `step4_loop-ten-seeds.jsonl` |
| `steps/step5_limits.py` (guard: a page was read) | held for a person: 8. Said yes: 2 (seeds 9 and 10). Wrong answers out: 0 | `step5_limits-ten-seeds.jsonl` |
| `steps/step5_limits.py` on `qwen2.5:7b` | list, read version 8, decide yes: 10 of 10 | `step5_limits-ten-seeds-qwen2.5-7b.jsonl` |

Step 4 offers the model yes and no. Step 5 and the finished agent also offer cannot_tell. That is why step 4 (2 yes,
8 no) and the finished agent with the guard off (4 yes, 6 no) are not the same count.

## The same job with no model

`python3 plain.py` is told which page is current, reads the limit from it and compares two numbers. It is right every time, in no time, with
no tokens. For this refund you do not need a model. The agent is here to learn how one works, on a job small enough
to check by hand.
