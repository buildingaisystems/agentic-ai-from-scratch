"""Lessons 4 and 5 on three rented models, with the lessons' own code. You do not need this to follow the course.

    python3 run_rented.py 4 <model>                     every part of lesson 4 that is not saved yet
    python3 run_rented.py 4 <model> --tries 1           only the first try of each
    python3 run_rented.py 4 <model> warehouse tidy      only these parts
    python3 run_rented.py 5 <model>                     lesson 5
    python3 run_rented.py spent                         what was spent so far. Calls nothing

The runs are saved next to the local ones, in the lesson's runs/ folder. A saved run is never repeated.
Every job is a program of its own: the lessons' files count some things in one place, for one run at a time.
"""

import argparse
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import rented

LESSONS = Path(__file__).parent.parent


def lesson(number, tries):
    """The lesson's own run_all.py, with one thing changed: who answers."""
    folder = str(LESSONS / f"lesson-0{number}")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import model
    import run_all
    model.local_model = rented.rented_model
    if number == 4:
        run_all.SEEDS = run_all.SEEDS[:tries]
    else:
        run_all.TRIES = run_all.TRIES[:tries]
    return run_all


def write_notebook(name, tries, count, seed):
    run_all = lesson(4, tries)
    path = run_all.notebook_file(name, count, seed)
    if not path.exists():
        trace = run_all.model.Trace(quiet=True)
        run_all.notebook.keep(rented.rented_model(name), count, trace)
        trace.save(path)
        print("notebook", name, count, seed, "done", flush=True)


def part(name, tries, which):
    lesson(4, tries).WORK[which](name)


def desk(name, tries):
    lesson(5, tries).run(name)


def together(jobs):
    """Run every job at the same time. The first error stops the program, after the others have ended."""
    with ProcessPoolExecutor(max_workers=8, max_tasks_per_child=1) as pool:
        for each in [pool.submit(*job) for job in jobs]:
            each.result()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("lesson", choices=["4", "5", "spent"])
    parser.add_argument("model", nargs="?", choices=list(rented.PRICE))
    parser.add_argument("parts", nargs="*")
    parser.add_argument("--tries", type=int, default=10)
    args = parser.parse_args()
    if args.lesson == "4":
        run_all = lesson(4, args.tries)
        parts, first = args.parts or run_all.PARTS, []
        if "recall" in parts:
            first = [(write_notebook, args.model, args.tries, count, seed) for count in run_all.hotel.SIZES for seed in run_all.SEEDS]
        together(first + [(part, args.model, args.tries, which) for which in parts if which not in ("recall", "tidy")])
        for which in ("recall", "tidy"):        # each needs the notebooks written above
            if which in parts:
                together([(part, args.model, args.tries, which)])
    elif args.lesson == "5":
        together([(desk, args.model, args.tries)])
    print(f"{args.model or ''} ${rented.spent():.2f} of ${rented.CAP:.2f} spent in all")


if __name__ == "__main__":
    main()
