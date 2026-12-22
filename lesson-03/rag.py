"""Search, then write: retrieval-augmented generation (RAG).

Your code searches. Your code puts the best five passages in the prompt,
each under its source id. Then the model is called once, and it must
answer in a fixed shape: found, answer, source, line.

    python3 rag.py                                       the first question, on a local model
    python3 rag.py --question q13 --model qwen2.5:7b     pick the question and the model
    python3 rag.py --search both                         search by words and meaning together
    python3 rag.py --ask "Can I pay with a gift card?"   your own question

By lesson 1's test this is a workflow, not an agent: your code chose
every step. The model only wrote the last one.
"""

import argparse
import time

import both
import citation
import grade
import meaning_search
import model
import passages
import word_search

BRIEF = (
    "You answer questions from the help centre of an online shop. "
    "Use only the help centre text you are shown, never what you know from elsewhere. "
    "Some policies have older versions. Only the current version applies. "
    "The policy register says which version is current. "
    "Your answer has four fields. "
    "found: true if the text you were shown holds the answer, false if it does not. Do not guess. "
    "answer: the answer in one or two sentences, with the exact figure from the text. "
    "For a list, name every entry. "
    "For a yes or no question, start the answer with Yes or No. "
    "source: the id of the one text you rely on. Each text has its id in square brackets above it. "
    "line: one line copied word for word from that text. "
    "If found is false, leave source and line empty."
)

TEXT = {"type": "string"}
SHAPE = {       # the reply must be JSON with exactly these four fields
    "type": "object",
    "properties": {"found": {"type": "boolean"}, "answer": TEXT, "source": TEXT, "line": TEXT},
    "required": ["found", "answer", "source", "line"],
}
NUM_CTX = 4096      # five passages and the brief are about 700 tokens


def searches(folder=passages.PAGES, vectors_file=meaning_search.HERE / "vectors.json"):
    """The three searches over one folder of pages, ready to use: search(query) -> [(source, score), ...]."""
    texts = passages.load(folder)
    prepared = word_search.index(texts)
    vectors = meaning_search.load_vectors(texts, vectors_file)
    return texts, {
        "words": lambda query, top=5: word_search.search(query, prepared, top),
        "meaning": lambda query, top=5: meaning_search.search(query, vectors, top),
        "both": lambda query, top=5: both.search(query, prepared, vectors, top),
    }


def show(texts, sources):
    """Passages as the model sees them: each one under its source id."""
    return "\n\n".join(f"[{source}]\n{texts[source]}" for source in sources)


def rag(ask, question, search, texts, trace):
    """Search, then one model call. Returns the answer, or None if the reply is not one."""
    results = search(question)                  # step 1: your code searches
    trace.add("search", query=question, results=results)
    found = show(texts, [source for source, _ in results])
    messages = [                                # step 2: your code builds the prompt
        {"role": "system", "content": BRIEF},
        {"role": "user", "content": f"Passages from the help centre:\n\n{found}\n\nQuestion: {question}"},
    ]
    trace.add("model_request", messages=messages)
    reply = ask(messages, shape=SHAPE)          # step 3: the model writes
    trace.add("model_reply", reply=reply)
    return grade.read_answer(reply["message"]["content"])


def run(ask, question, search, texts, quiet=False):
    trace = model.Trace(quiet)
    started = time.time()
    answer = rag(ask, question, search, texts, trace)
    result = {"answer": answer, **trace.counts(), "seconds": round(time.time() - started, 1)}
    trace.add("result", **result)
    return result, trace


def report(question, result, folder=passages.PAGES):
    """Print an answer with its marks. question is None for a question of your own."""
    answer = result["answer"]
    all_texts, current = citation.load_texts(folder)      # the pages the answer was found in
    print()
    if answer is None:
        print("No usable answer.")
    else:
        print("Found:   ", answer["found"])
        print("Answer:  ", answer["answer"])
        print("Source:  ", answer["source"])
        print("Line:    ", answer["line"])
        if answer["found"]:
            print("Citation:", citation.check(answer["source"], answer["line"], all_texts, current))
    if question:
        print("Marks:   ", grade.grade(question, answer, all_texts, current))
    print("Model calls:", result["model_calls"])
    print("Tokens in and out:", result["tokens_in"], "and", result["tokens_out"])
    print("Seconds:", result["seconds"])
    if result["prompts_cut"]:
        print("WARNING: the server probably cut a prompt. Raise num_ctx.")


def pick_question(args):
    """The question to ask: one from questions.json, or your own text."""
    if args.ask:
        return None, args.ask
    question = next(q for q in grade.load_questions() if q["id"] == args.question)
    return question, question["question"]


def main():
    parser = argparse.ArgumentParser(description="Search, then write.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--question", default="q05", help="an id from questions.json")
    parser.add_argument("--ask", help="your own question")
    parser.add_argument("--search", choices=["words", "meaning", "both"], default="meaning")
    args = parser.parse_args()

    question, text = pick_question(args)
    texts, search = searches()
    print(f"model: {args.model}, search: {args.search}")
    print("question:", text)
    result, _ = run(model.local_model(args.model, args.seed, NUM_CTX), text, search[args.search], texts)
    report(question, result)


if __name__ == "__main__":
    main()
