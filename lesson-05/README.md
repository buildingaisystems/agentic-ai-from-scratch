# Lesson 5: does it work?

The code from lesson 5 of Agentic AI from Scratch. [Watch the video](https://www.youtube.com/watch?v=XpAR3zFNynE).

Plain Python, standard library only. New here? The set-up is in the [course README](../README.md#set-up-once).
The small model from lesson 2 is enough to run your own test:

    ollama pull llama3.2:3b

Four of the files call no model at all. They count over replies that are already saved, so you can start with those.

| Chapter | File | What it shows | Needs a model |
| --- | --- | --- | --- |
| Thursday | `markers.py --shrugs` | Twelve answers that all got a point, in full. | no |
| You do the marking | `page.md` | The bike shop's one page of prices and rules. | no |
| A program with a pencil | `markers.py` | The same 1,500 saved answers of lesson 3, marked three ways. | no |
| The judge | `judge.py` | A model marks 51 real replies. The marks it is compared with were written first. | yes |
| Once is luck | `again.py` | The same question ten times, and how often three in a row are right. | no |
| Better can be worse | `desk.py`, `one_test.py` | The desk in two versions, and one whole test from top to bottom. | yes |
| What waits for a person | `line.py` | Draw a line at "how sure are you?" and watch the queue. | no |

Good first commands:

    python3 markers.py --shrugs
    python3 again.py
    python3 one_test.py

`one_test.py` is the one to copy for your own agent. Change the question, change what should happen, and keep the file
that remembers every word.

`model.py` is the model call and the trace from lessons 3 and 4. `test_lesson.py` checks the code with fixed replies
and needs no model:

    python3 test_lesson.py

`run_all.py` and `run_judge.py` make every run on the local models and write [RESULTS.md](RESULTS.md) and
[RESULTS-judge.md](RESULTS-judge.md). A saved run is never repeated, and `--results` only writes the tables.

The Claude, GPT and Gemini rows were run once through their makers' APIs. Nothing here calls them, so you need no
account. See [`../reference/`](../reference).

`judge/marks.json` holds the marks for the 51 replies. They were written before any judge saw a reply. The shop, its
page and its customers are invented.
