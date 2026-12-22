"""Look around: an agent with no prepared search at all.

Nothing is cut into passages and nothing is turned into numbers. The
agent gets what you have at a terminal: list the files, read a file,
and find a piece of text in the files.

    python3 look_around.py                                      a list question, on a local model
    python3 look_around.py --question q05 --model qwen2.5:7b    pick the question and the model
    python3 look_around.py --ask "Can I return a gift card?"    your own question
    python3 look_around.py --pages grown/600/pages              a bigger help centre

It is the same loop as agent.py with other tools. find_text only finds
the exact text it is given, so "money back" finds nothing here either.
The model has to think of the word the page would use.
"""

import argparse

import agent
import model
import passages
import rag
from model import tool

TEXT = {"type": "string"}
TOOLS = [
    tool("list_pages", "List the names of the help centre pages."),
    tool("read_page", "Read one page by its name.", name=TEXT),
    tool("find_text", "Find the lines that hold an exact piece of text, in any page. "
         "Capital letters do not matter. Returns each line with its page name.", words=TEXT),
    agent.ANSWER,
]
BRIEF = (rag.BRIEF + " The id of a page is its file name. Look around with the tools. "
         "When you have what you need, call answer.")
NUM_CTX = 32768     # a long list of page names and eight calls can pass 8,000 tokens
MAX_CALLS = 8       # two more than agent.py: a page has to be found before it can be read
LIST_LIMIT = 200    # list_pages shows this many names at most
FIND_LIMIT = 20     # find_text shows this many lines at most


def lookups(pages):
    """The tools your code will run, over one set of pages: {name: text}."""
    def list_pages():
        names = sorted(pages)
        listed = ", ".join(names[:LIST_LIMIT])
        if len(names) > LIST_LIMIT:
            listed += f" ... and {len(names) - LIST_LIMIT} more pages. Use find_text to narrow it down."
        return listed

    def read_page(name):
        if name not in pages:
            raise ValueError(f"no page is called {name}. Use list_pages or find_text to see the names.")
        return f"[{name}]\n{pages[name]}"

    def find_text(words):
        wanted = str(words).lower()
        hits = [f"[{name}] {line}" for name, page in pages.items()
                for line in page.splitlines() if wanted in line.lower()]
        if not hits:
            return f"No line holds the text {words!r}. Try fewer words, or other words."
        found = "\n".join(hits[:FIND_LIMIT])
        if len(hits) > FIND_LIMIT:
            found += f"\n... and {len(hits) - FIND_LIMIT} more lines. Use more exact words."
        return found

    return {"list_pages": list_pages, "read_page": read_page, "find_text": find_text}


def main():
    parser = argparse.ArgumentParser(description="An agent that looks around the pages.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--question", default="q09", help="an id from questions.json")
    parser.add_argument("--ask", help="your own question")
    parser.add_argument("--pages", default=passages.PAGES, help="the folder of pages to look around in")
    parser.add_argument("--max-calls", type=int, default=MAX_CALLS)
    parser.add_argument("--save")
    args = parser.parse_args()

    question, text = rag.pick_question(args)
    pages = passages.load_pages(args.pages)
    print(f"model: {args.model}, {len(pages)} pages")
    print("question:", text)
    ask = model.local_model(args.model, args.seed, NUM_CTX)
    result, trace = agent.run(ask, text, BRIEF, TOOLS, lookups(pages), max_calls=args.max_calls)
    rag.report(question, result, args.pages)
    if args.save:
        trace.save(args.save)


if __name__ == "__main__":
    main()
