"""The two arms of lesson 4 that were added after the first count, on the rented models.

    python3 run_added.py <model>             real_desk.py, one try of each request
    python3 run_added.py <model> notebooks   the untidy hundred-day notebooks of llama3.2:3b, read as they are and after a careful tidy

The runs are saved in ../lesson-04/runs/real-desk/ and runs/tidy-other/. A saved run is never repeated.
"""

import sys
from concurrent.futures import ProcessPoolExecutor

import rented
import run_rented


def one_way(name, way):
    run_all = run_rented.lesson(4, 1)
    import real_desk
    book = run_all.Book("real-desk", name)
    ask = rented.rented_model(name)
    for request, wanted in run_all.forty_tools.REQUESTS:
        def work(trace):
            picked, found = real_desk.choose(ask, way, request, trace)
            return {"picked": picked, "wanted": wanted, "right": picked == wanted, "was_there": wanted in found}
        book.run((way, wanted, 1), work)


def one_notebook(name, seed, writer="llama3.2:3b"):
    rented.MAX_TOKENS = 16000       # a long notebook to rewrite: at 4,000 one model was still thinking when it was cut off
    run_all = run_rented.lesson(4, seed)
    book = run_all.Book("tidy-other", name)
    ask = rented.rented_model(name)
    kept = run_all.tidy.last_notebook(run_all.notebook_file(writer, 100, seed))
    for way in ("as it was", "with care"):
        def work(trace):
            notes = kept if way == "as it was" else run_all.tidy.tidy(ask, way, kept, trace)
            answers = {}
            for question in run_all.hotel.QUESTIONS:
                answer = run_all.recall.ask_later(ask, "\n".join(notes), question, trace)
                answers[question["id"]] = [run_all.recall.mark(question, answer), answer]
            return {"writer": writer, "before": len(kept), "after": len(notes), "notes": notes, "answers": answers}
        book.run((way, seed), work)


if __name__ == "__main__":
    name = sys.argv[1]
    if "notebooks" in sys.argv:
        with ProcessPoolExecutor(max_workers=3) as pool:
            for each in [pool.submit(one_notebook, name, seed) for seed in (1, 2, 3)]:
                each.result()
        sys.exit(print(name, f"${rented.spent():.2f} spent in all"))
    run_rented.lesson(4, 1)
    import real_desk
    with ProcessPoolExecutor(max_workers=3) as pool:
        for each in [pool.submit(one_way, name, way) for way in real_desk.WAYS]:
            each.result()
    print(name, f"${rented.spent():.2f} spent in all")
