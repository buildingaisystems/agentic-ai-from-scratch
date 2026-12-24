"""Lesson 5's judges on a rented model: python3 run_rented_judge.py <model>. A saved run is never repeated."""

import sys

import rented
import run_rented

if __name__ == "__main__":
    sys.path.insert(0, str(run_rented.LESSONS / "lesson-05"))
    import model
    import run_judge
    model.local_model = rented.rented_model
    run_judge.run(sys.argv[1])
    print(sys.argv[1], f"${rented.spent():.2f} spent in all")
