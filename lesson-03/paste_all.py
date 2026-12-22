"""Paste everything: no search at all.

Every page goes into the prompt, the question goes last, and the model
is called once. It answers in the same shape as rag.py.

    python3 paste_all.py                                      the first question, on a local model
    python3 paste_all.py --question q09 --model qwen2.5:7b    pick the question and the model
    python3 paste_all.py --ask "Can I pay with a gift card?"  your own question

Sixty pages are about 9,000 tokens, so this fits. Look at "Tokens in":
you pay for every page on every question. The pages come first and the
question last, so the server can keep its work on the pages from one
question to the next. The first question is slow, the next ones are faster.
"""

import argparse
import time

import grade
import model
import passages
import rag

NUM_CTX = 32768     # sixty pages are about 9,000 tokens. Twice that, and room to answer.


def paste_all(ask, question, pages, trace):
    """One model call with every page in the prompt. Returns the answer, or None."""
    everything = rag.show(pages, sorted(pages))
    messages = [
        {"role": "system", "content": rag.BRIEF},
        {"role": "user", "content": f"Every page of the help centre:\n\n{everything}\n\nQuestion: {question}"},
    ]
    trace.add("model_request", messages=messages)
    reply = ask(messages, shape=rag.SHAPE)
    trace.add("model_reply", reply=reply)
    return grade.read_answer(reply["message"]["content"])


def run(ask, question, pages, quiet=False):
    trace = model.Trace(quiet)
    started = time.time()
    answer = paste_all(ask, question, pages, trace)
    result = {"answer": answer, **trace.counts(), "seconds": round(time.time() - started, 1)}
    trace.add("result", **result)
    return result, trace


def main():
    parser = argparse.ArgumentParser(description="Every page in one prompt.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--question", default="q05", help="an id from questions.json")
    parser.add_argument("--ask", help="your own question")
    args = parser.parse_args()

    question, text = rag.pick_question(args)
    pages = passages.load_pages()
    print(f"model: {args.model}, {len(pages)} pages, {sum(map(len, pages.values()))} characters")
    print("question:", text)
    result, _ = run(model.local_model(args.model, args.seed, NUM_CTX), text, pages)
    rag.report(question, result)


if __name__ == "__main__":
    main()
