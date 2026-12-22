# Lesson 3: how does an agent find what it needs?

The code from [lesson 3](https://www.youtube.com/watch?v=cIJZxRxGhoE) of Agentic AI from Scratch.

Plain Python, standard library only. A local Ollama server does the model work. New here? The set-up is in the
[course README](../README.md#set-up-once). This lesson needs one more model than lesson 2:

    ollama pull llama3.2:3b
    ollama pull nomic-embed-text

Each file is one idea, and each starts with a note on what it shows and how to run it.

A two-page [practice sheet](practice-sheet.pdf) goes with the lesson: the set-up, the files, the four tasks from the end of the video and six questions to check yourself.

| Sitting | File | What it is |
| --- | --- | --- |
| 1 | `word_search.py` | Search by exact words. Try "locked out". |
| 1 | `meaning_search.py` | Text as numbers from a local model, saved once, compared by multiply and add. |
| 1 | `passages.py` | Pages cut into numbered passages with a source id. |
| 2 | `rag.py` | Search, then write. One model call, an answer in a fixed shape. |
| 2 | `citation.py` | The citation check: is the quoted line really in the cited source? |
| 3 | `agent.py` | Search as a tool. Lesson 2's loop with `search`, `read_passage` and `answer`. |
| 4 | `both.py` | Word search and meaning search in one result. |
| 4 | `paste_all.py` | Every page in one prompt. |
| 4 | `look_around.py` | An agent with `list_pages`, `read_page` and `find_text`. |
| 4 | `grow.py`, `check_grown.py` | The help centre grown to 600 and 6,000 pages, and the proof that no answer changed. |
| 4 | `timing.py` | Compare with everything, timed as the passages grow. |

Shared by all of them: `model.py` (the model call with the context length set and checked, and the
trace of a run), `grade.py` (the grader), `test_grade.py` and `test_agent.py` (tests, no model needed).

`run_all.py` runs every design on the 20 questions in `questions.json`, saves every run under `runs/`
and writes `RESULTS.md` and `RESULTS-by-question.md` from the saved runs.

The last rows of each table are one rented model, run once for reference, with what its runs cost.
`run_all.py` never calls it, so you need no account. See [`../reference/`](../reference).

The pages in `pages/` and the questions are fixed. `grown/` is built by `grow.py` and is not committed.
