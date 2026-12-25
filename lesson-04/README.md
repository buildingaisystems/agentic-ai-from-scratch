# Lesson 4: what should an agent remember?

The code from lesson 4 of Agentic AI from Scratch. [Watch the video](https://www.youtube.com/watch?v=tz4-GSUjYEU).

Plain Python, standard library only. New here? The set-up is in the [course README](../README.md#set-up-once).
The small model from lesson 2 is enough to run most of it:

    ollama pull llama3.2:3b

You can also read along with no model at all. Every run behind every number in the video is saved under `runs/`, one
step per line, and [RESULTS.md](RESULTS.md) is written from those files.

| Chapter | File | What it shows |
| --- | --- | --- |
| Monday, Tuesday | `two_days.py` | A customer explains a broken lamp on Monday and asks for news on Tuesday: nothing kept, a notebook, a notebook and the live order page. |
| Keep everything | `hotel.py`, `recall.py` | One day, ten days and a hundred days of talk at a hotel desk, all of it sent with every question. |
| A notebook | `notebook.py` | The model gets two small tools, add a note and cross one out, and reads its own notes the next day. |
| One wrong line | `warehouse.py` | The live stock sheet is one call away. Can a wrong note still win? |
| Throwing away | `tidy.py` | A notebook of a hundred days, tidied at night in two ways. |
| Stopped halfway | `office_move.py` | Ten jobs, and the power goes after five. What does the next run do? |
| Too many tools | `forty_tools.py`, `real_desk.py` | Forty tool descriptions on the desk or on a shelf, and then 98 more from one real service. |

Good first commands:

    python3 two_days.py
    python3 notebook.py --show
    python3 office_move.py
    python3 real_desk.py --desk

Shared by all of them: `model.py`, the model call and the trace, which is lesson 3's file. `test_lesson.py` checks the
code with fixed replies and needs no model:

    python3 test_lesson.py

`run_all.py` runs every experiment on the local models and writes `RESULTS.md`. A saved run is never repeated, so you
can stop it and start it again. `--results` only writes the tables.

The Claude, GPT and Gemini rows were run once through their makers' APIs. `run_all.py` never calls them, so you need no
account. See [`../reference/`](../reference).

The hotel, the shop, the warehouse, the office and everyone in them are invented. `github/tools.json` is not: it holds
98 tool descriptions of GitHub's own public server, word for word, with its licence beside it.
