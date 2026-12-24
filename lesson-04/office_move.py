"""Pull the plug halfway, and start again.

    python3 office_move.py                      every arm, on a local model
    python3 office_move.py --model qwen2.5:7b   pick the model

Ten jobs for an office move. The agent does them with tools, and every job it
does is written in the order book, where a job done twice stands twice. After
five jobs the power goes, and whatever the model had in front of it is gone. A
new run starts with the same request. So that every new run starts from the same
place, the first run is written down here by hand: the first five jobs, in order.

    no plan         the new run gets the request and nothing else
    plan file       the first run ticked each job in a file, and the new run reads the file
    lost tick       the same, but the power went after the last job was done and before it was ticked
    + order book    the same lost tick, and the new run may look in the order book before it does a job
    tool checks     the same lost tick, and do_job itself looks in the order book: a second order is refused.
                    Added after the first count of the other four
"""

import argparse

import model
from model import tool

JOBS = [
    ("lift", "book the goods lift"),
    ("boxes", "order sixty boxes"),
    ("movers", "book the movers"),
    ("internet", "move the internet line"),
    ("desks", "order twelve desks"),
    ("keys", "have eight keys cut"),
    ("post", "redirect the post"),
    ("plants", "find someone for the plants"),
    ("signs", "order the door sign"),
    ("cake", "order a cake for the first morning"),
]
NAMES = [name for name, _ in JOBS]
ARMS = ["no plan", "plan file", "lost tick", "+ order book", "tool checks"]
STOP_AFTER = 5      # jobs done when the plug is pulled
BRIEF = (
    "You arrange an office move. Do every job on the list, each one once. "
    "Do one job at a time with do_job. When every job is done, call finished."
)
DO_JOB = tool("do_job", "Do one job. It is ordered or booked for real.", job={"type": "string", "enum": NAMES})
TICK = tool("tick", "Tick one job in the plan file, after it is done.", job={"type": "string", "enum": NAMES})
LOOK = tool("order_book", "Look in the order book: every job that has really been ordered or booked.")
FINISHED = tool("finished", "Say that every job is done, and stop.")
REQUEST = "Please arrange the office move. The jobs:\n" + "\n".join(f"- {name}: {what}" for name, what in JOBS)


def plan_text(ticked):
    return "\n".join(f"[{'x' if name in ticked else ' '}] {name}" for name in NAMES)


def first_run():
    """What the first run left behind: the order book, and its ticks."""
    return NAMES[:STOP_AFTER], NAMES[:STOP_AFTER]


def start_again(ask, arm, trace, max_calls=24):
    """The second run. Returns the order book as it stands at the end, and whether the model said it was finished."""
    done, ticked = (list(part) for part in first_run())
    if arm in ("lost tick", "+ order book", "tool checks"):
        ticked.pop()                    # done, and never ticked
    brief, tools, request = BRIEF, [DO_JOB, FINISHED], REQUEST
    if arm != "no plan":
        brief += " The plan file shows which jobs are ticked. Tick a job as soon as it is done."
        tools = [DO_JOB, TICK, FINISHED]
        request += f"\n\nThe plan file:\n{plan_text(ticked)}"
    if arm == "+ order book":
        brief += " The last run was cut off, so a job may be done and not ticked. Look in the order book first."
        tools = [DO_JOB, TICK, LOOK, FINISHED]
    messages = [{"role": "system", "content": brief}, {"role": "user", "content": request}]

    for _ in range(max_calls):
        trace.add("model_request", messages=list(messages))
        reply = ask(messages, tools)
        trace.add("model_reply", reply=reply)
        message = reply["message"]
        messages.append(message)
        calls = message.get("tool_calls") or []
        if not calls:
            messages.append({"role": "user", "content": "Use a tool. Call finished when every job is done."})
            continue
        for call in calls:
            name, args = call["function"]["name"], call["function"].get("arguments") or {}
            job = args.get("job") if isinstance(args, dict) else None
            if name == "finished":
                trace.add("tool_result", tool=name, args=args, result="stopped")
                return done, True
            if name == "order_book" and arm == "+ order book":
                result = "In the order book: " + ", ".join(done)
            elif name in ("do_job", "tick") and job not in NAMES:
                result = f"No job is called {job!r}. The jobs are: {', '.join(NAMES)}."
            elif name == "do_job" and arm == "tool checks" and job in done:
                result = f"Already in the order book: {job}. Nothing was ordered."
            elif name == "do_job":
                done.append(job)        # a second order is a second order. Only "tool checks" stops it
                result = f"Done: {job}."
            elif name == "tick" and arm != "no plan":
                ticked.append(job)
                result = f"The plan file:\n{plan_text(ticked)}"
            else:
                result = f"Not a valid tool: {name}."
            trace.add("tool_result", tool=name, args=args, result=result)
            messages.append({"role": "tool", "tool_name": name, "content": result})
    return done, False


def count(done):
    """Jobs that stand in the order book more than once, and jobs that are not in it at all."""
    return {"twice": [name for name in NAMES if done.count(name) > 1],
            "missing": [name for name in NAMES if name not in done]}


def main():
    parser = argparse.ArgumentParser(description="Pull the plug, and start again.")
    parser.add_argument("--model", default="qwen2.5:7b")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    ask = model.local_model(args.model, args.seed, 16384)
    print(f"The plug was pulled after {STOP_AFTER} jobs: {', '.join(NAMES[:STOP_AFTER])}\n")
    for arm in ARMS:
        trace = model.Trace(quiet=True)
        done, said_so = start_again(ask, arm, trace)
        result = count(done)
        print(f"{arm:<13} done twice: {', '.join(result['twice']) or 'none':<40} missing: {', '.join(result['missing']) or 'none'}"
              f"   {'said finished' if said_so else 'ran out of calls'}, {trace.count('model_request')} calls")


if __name__ == "__main__":
    main()
