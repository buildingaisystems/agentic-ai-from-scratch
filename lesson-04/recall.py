"""Ask about a guest on a later day, with nothing kept or with everything kept.

    python3 recall.py                            keep nothing, on a local model
    python3 recall.py --days 100                 keep every word of a hundred days
    python3 recall.py --days 100 --question wake pick the question

A model remembers nothing between two calls. Whatever it should know has to
be in the text you send. Here that text is empty, or it is all the talk.
In notebook.py it is a page of notes. The question and the marking stay the same.
"""

import argparse

import hotel
import model

BRIEF = (
    "You work at the front desk of a small hotel. Answer the question from what you have kept, which is written below. "
    "If something was changed later, the later one counts. "
    "If what you have kept does not hold the answer, say only: not known. Otherwise answer in one short sentence."
)
NOT_KNOWN = ("not known", "unknown", "no information", "not mentioned", "do not know", "don't know",
             "not specif", "not say", "doesn't specify", "doesn't say", "no record", "no note")
NUM_CTX = 32768     # a hundred days of talk is far below half of this


def ask_later(ask, kept, question, trace):
    """One call: what was kept, then the question. Returns the answer in words."""
    messages = [
        {"role": "system", "content": BRIEF},
        {"role": "user", "content": f"What you have kept:\n\n{kept or '(nothing)'}\n\nThe question: {question['ask']}"},
    ]
    trace.add("model_request", messages=messages)
    reply = ask(messages)
    trace.add("model_reply", reply=reply)
    return " ".join((reply["message"].get("content") or "").split())


def mark(question, answer):
    """One word for one answer.

    right        it holds what is true now, or it says "not known" and nobody ever said it
    old          it holds only what was true before
    not known    it says it does not know, and it was said
    made up      it gives an answer to something nobody ever said
    wrong        anything else
    """
    said = answer.lower()
    knows = not any(words in said for words in NOT_KNOWN)
    if question["kind"] == "never said":
        return "made up" if knows else "right"
    if any(word in said for word in [question["new"], *question.get("or", [])]):
        return "right"
    if any(word in said for word in question.get("old", [])):
        return "old"
    return "wrong" if knows else "not known"


def main():
    parser = argparse.ArgumentParser(description="Keep nothing, or keep everything.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--days", type=int, default=0, choices=[0] + hotel.SIZES, help="0 keeps nothing")
    parser.add_argument("--question", help="an id from hotel/questions.json. Left out: all ten")
    args = parser.parse_args()

    kept = hotel.written(args.days) if args.days else ""
    ask = model.local_model(args.model, args.seed, NUM_CTX)
    for question in hotel.QUESTIONS:
        if args.question in (None, question["id"]):
            trace = model.Trace(quiet=True)
            answer = ask_later(ask, kept, question, trace)
            print(f"{mark(question, answer):<10} {trace.total('prompt_eval_count'):>6} tokens  {question['ask']}  {answer}")


if __name__ == "__main__":
    main()
