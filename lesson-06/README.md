# Lesson 6: do you need a second agent?

The code from lesson 6 of Agentic AI from Scratch.

Plain Python, standard library only. New here? The set-up is in the [course README](../README.md#set-up-once).
The small free model from lesson 2 is enough. You can also read every saved run without any model.

| Chapter | File | What it shows | Needs a model |
| --- | --- | --- | --- |
| It was checked. It was still wrong | `second_look.py` | An agent answers, a second one checks, and both know the same too little. | yes |
| The second agent, or the second look? | `score.py` | Ten headlines: with a critic, and with nothing but "look at it again". | no |
| Two right answers that do not fit | `party.py` | Which dinner works in which place, and what 30 pairs of agents chose. | no |
| It was sent. It was not read | `clock.py` | One evening with an inbox, minute by minute. | no |

`papers.py` holds everything the agents get to read. `ask.py` sends one prompt to one model.

Good first commands:

    python3 score.py
    python3 party.py
    python3 clock.py
    python3 clock.py look

With the model on your own computer:

    python3 second_look.py

Now add the parcel's paper and ask the checker again:

    python3 -i second_look.py
    >>> print(check(reply, ORDER + PARCEL))

Your replies will differ from ours, and a small model may do worse or better than the ones below.

To read what was sent and what came back, word for word:

    python3 read_run.py
    python3 read_run.py runs/chair/gemini-big-4.json

Tests, no model needed:

    python3 test_lesson.py

## Which models were in the video?

The video only says "a big one" and "a small one". These are the names:

| | big | small |
| --- | --- | --- |
| Anthropic | Claude Opus 5.6 | Claude Haiku 5.5 |
| OpenAI | gpt-6.3-astra | gpt-6-luna |
| Google | Gemini 4 Neon (high) | Gemini 4 Hydrogen (low) |

They ran through the makers' own command line apps, in an empty folder and with no tools. An app puts its own
instructions in front of a prompt. We can't see those, so `runs/` holds what we sent and what came back.

**The chair.** Three big models, five tries each. The checker passed a wrong reply 15 times out of 15. Told to be
strict, 13 times. With the parcel's paper in front of it, never.

**Ten headlines.** Right headlines out of 50, five tries each:

| | alone | with a critic | looked again once | looked again twice |
| --- | --- | --- | --- | --- |
| Claude Opus 5.6 | 50 | 50 | 50 | 50 |
| gpt-6.3-astra | 50 | 50 | 50 | 50 |
| Gemini 4 Neon | 50 | 50 | 50 | 50 |
| Claude Haiku 5.5 | 46 | 50 | 48 | 50 |
| gpt-6-luna | 10 | 14 | 16 | 29 |
| Gemini 4 Hydrogen | 50 | 50 | 50 | 50 |

The bars in the video are gpt-6-luna. This was one awkward job and five tries. It shows what can happen, not which
model is better.

**The party.** All six models, five tries each. 6 of 30 pairs did not fit. With the chosen place in the prompt, 0 of 30.

The shop, its customers and the party are invented. The study in chapter 4 is Anthropic's own, linked under the video.
