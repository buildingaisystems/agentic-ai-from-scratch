"""One run is a story, not a result. This runs a step file ten times, each with a different seed.

It does not change the step file. It reads it, swaps the seed, runs it, and saves
what it printed, so the count comes from the same lines you typed.

    python3 steps/ten_seeds.py step4_loop.py
    python3 steps/ten_seeds.py step5_limits.py
    python3 steps/ten_seeds.py step5_limits.py qwen2.5:7b      the same file, another model
"""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
RUNS = HERE.parent / "runs"
SEED_LINE = '"seed": 1'
MODEL_LINE = 'MODEL = "llama3.2:3b"'
RUNNER = "import sys; exec(compile(sys.stdin.read(), sys.argv[1], 'exec'), {'__name__': '__main__', '__file__': sys.argv[1]})"


def main():
    step = HERE / sys.argv[1]
    source = step.read_text()
    if source.count(SEED_LINE) != 1:
        raise SystemExit(f"{step.name} should set the seed in exactly one place.")

    saved = RUNS / f"{step.stem}-ten-seeds.jsonl"
    if len(sys.argv) > 2:      # a second word swaps the model too: ten_seeds.py step5_limits.py qwen2.5:7b
        model = sys.argv[2]
        if source.count(MODEL_LINE) != 1:
            raise SystemExit(f"{step.name} should name the model in exactly one place.")
        source = source.replace(MODEL_LINE, f'MODEL = "{model}"')
        saved = RUNS / f"{step.stem}-ten-seeds-{model.replace(':', '-')}.jsonl"
    counts = {}
    with open(saved, "w") as out:
        for seed in range(1, 11):
            code = source.replace(SEED_LINE, f'"seed": {seed}')
            try:
                done = subprocess.run([sys.executable, "-c", RUNNER, str(step)], input=code,
                                      capture_output=True, text=True, timeout=180)
                printed, ended = done.stdout, "finished" if done.returncode == 0 else "crashed"
            except subprocess.TimeoutExpired as late:   # a loop with no limit can go on for ever
                printed, ended = (late.stdout or b"").decode() if isinstance(late.stdout, bytes) else (late.stdout or ""), "stopped after 3 minutes"

            asked = [line.split("The model asks for: ")[1].split(" ")[0] for line in printed.splitlines() if "The model asks for: " in line]
            last = [line for line in printed.splitlines() if line.startswith(("Second approver needed:", "Held for a person"))]
            result = last[-1].split(":")[0] + (":" + last[-1].split(":")[1] if last and last[-1].startswith("Second") else "") if last else ended
            read_a_page = "  your code returns: '# " in printed     # a page's text starts with its heading
            out.write(json.dumps({"seed": seed, "ended": ended, "asked": asked, "result": result,
                                  "read_a_page": read_a_page, "printed": printed}) + "\n")
            key = f"{result}; {'read a page' if read_a_page else 'read no page'}"
            counts[key] = counts.get(key, 0) + 1
            print(f"seed {seed:>2}: {result}; asked for {', '.join(asked) or 'nothing'}; {'read a page' if read_a_page else 'read no page'}")

    print()
    for key, count in sorted(counts.items()):
        print(f"{count:>2} of 10  {key}")
    print("saved", saved.name)


if __name__ == "__main__":
    main()
