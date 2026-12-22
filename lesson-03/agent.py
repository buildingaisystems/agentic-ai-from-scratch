"""Search as a tool: lesson 2's agent, with search in its hands.

In rag.py your code searched once, with the question as it was asked.
Here the model decides what to search for, reads what comes back, and may
search again with a word it has just learned.

    python3 agent.py                                      a list question, on a local model
    python3 agent.py --question q09 --model qwen2.5:7b    pick the question and the model
    python3 agent.py --ask "Can I return a gift card?"    your own question
    python3 agent.py --save runs/mine.jsonl               save every step of the run

Try q09, "Which items cannot be returned?". The first search finds a page
that only names the list: "The items in Schedule C cannot be returned."
A second search, for Schedule C, finds the list itself.

The loop and its limits are lesson 2's. The model chooses each step.
Your code runs the step, checks it and counts.
"""

import argparse
import json
import re
import time

import grade
import model
import rag
from model import tool

TEXT = {"type": "string"}
ANSWER = tool("answer", "Give the final answer and end the task.",
              found={"type": "boolean"}, answer=TEXT, source=TEXT, line=TEXT)
TOOLS = [
    tool("search", "Search the help centre. Returns the five passages that match the query best, "
         "each under its id.", query=TEXT),
    tool("read_passage", "Read one passage by its id. An id is a page name, #, and a number.", id=TEXT),
    ANSWER,
]
BRIEF = rag.BRIEF + " Look things up with the tools. When you have what you need, call answer."
NUM_CTX = 16384     # six calls with five passages each stay far below half of this


def lookups(search, texts):
    """The tools your code will run, over one set of passages."""
    def search_tool(query):
        return rag.show(texts, [source for source, _ in search(str(query))]) or "No passage matches."

    def read_passage(id):
        if id not in texts:
            raise ValueError(f"no passage has the id {id}. Use an id from a search result.")
        return rag.show(texts, [id])

    return {"search": search_tool, "read_passage": read_passage}


def run_tool(tools, name, args):
    """Check one request from the model and run it.

    Returns two things: did the tool run (True or False), and text for the model.
    Whatever goes wrong, the model gets a sentence it can read. Nothing crashes.
    """
    if name not in tools:
        return False, f"Not a valid tool: {name}. The tools are: {', '.join(tools)}, answer."
    if not isinstance(args, dict):
        return False, "The arguments must be a JSON object."
    try:
        return True, tools[name](**args)
    except OSError:             # the embedding server did not answer: stop here, do not make the model guess
        raise
    except Exception as error:  # any other tool failure must not stop the agent
        return False, f"The tool failed: {error}"


def sources_in(text):
    """The source ids in a tool result. Each one stands in square brackets."""
    return set(re.findall(r"\[([^\[\] ]+\.md(?:#\d+)?)\]", text))


def agent(ask, question, brief, tool_list, tools, trace, max_calls=6):
    """The loop. Returns the answer, or None if the model calls ran out first."""
    messages = [
        {"role": "system", "content": brief},
        {"role": "user", "content": question},
    ]
    shown = set()           # every source id a tool has put in front of the model
    looked = 0              # how many lookups have run
    asked_before = set()

    while trace.count("model_request") < max_calls:      # the counter: checked before every call
        trace.add("model_request", messages=list(messages))   # exactly what is sent
        reply = ask(messages, tool_list)
        trace.add("model_reply", reply=reply)
        message = reply["message"]
        messages.append(message)
        calls = message.get("tool_calls") or []

        if not calls:  # the model wrote text, or nothing, and asked for no tool
            messages.append({"role": "user", "content": "Use a tool. Call answer when you are ready."})
            continue

        shown_before = set(shown)    # what the model had in front of it when it wrote this reply
        looked_before = looked

        for call in calls:
            name = call["function"]["name"]
            args = call["function"].get("arguments") or {}

            ran = False
            if name == "answer":
                answer = grade.read_answer(args)
                if answer is None:
                    result = "answer needs four fields: found (true or false), answer, source and line."
                elif not looked_before:     # the model says it knows. Did a tool run?
                    result = "You have not looked at anything yet. Look first, then answer in your next reply."
                elif answer["found"] and answer["source"] not in shown_before:
                    result = (f"You have not been shown a text with the id {answer['source']!r}. "
                              "The source must be an id from an earlier tool result, copied exactly.")
                else:
                    return answer
            else:
                request = json.dumps([name, args], sort_keys=True)
                if request in asked_before:
                    result = "You already asked for exactly this. Use what you have, or call answer."
                else:
                    asked_before.add(request)
                    ran, result = run_tool(tools, name, args)
                    if ran:
                        looked += 1
                        shown |= sources_in(result)

            trace.add("tool_result", tool=name, args=args, ran=ran, result=result)
            messages.append({"role": "tool", "tool_name": name, "content": result})

    return None     # the agent used all its model calls without answering


def run(ask, question, brief, tool_list, tools, quiet=False, max_calls=6):
    trace = model.Trace(quiet)
    started = time.time()
    answer = agent(ask, question, brief, tool_list, tools, trace, max_calls)
    result = {"answer": answer, **trace.counts(), "seconds": round(time.time() - started, 1)}
    trace.add("result", **result)
    return result, trace


def main():
    parser = argparse.ArgumentParser(description="The agent of lesson 3: search as a tool.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--question", default="q09", help="an id from questions.json")
    parser.add_argument("--ask", help="your own question")
    parser.add_argument("--search", choices=["words", "meaning", "both"], default="meaning")
    parser.add_argument("--max-calls", type=int, default=6)
    parser.add_argument("--save")
    args = parser.parse_args()

    question, text = rag.pick_question(args)
    texts, search = rag.searches()
    print(f"model: {args.model}, search: {args.search}")
    print("question:", text)
    ask = model.local_model(args.model, args.seed, NUM_CTX)
    result, trace = run(ask, text, BRIEF, TOOLS, lookups(search[args.search], texts), max_calls=args.max_calls)
    rag.report(question, result)
    if args.save:
        trace.save(args.save)


if __name__ == "__main__":
    main()
