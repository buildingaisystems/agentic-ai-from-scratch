"""Cut pages into passages.

A whole page is too much to hand over when only one paragraph answers the
question. So each page is cut at its blank lines, and every passage gets a
source id: the page name plus a number, like refund-timing.md#1.

    python3 passages.py                    how many passages there are
    python3 passages.py schedule-c.md      the passages of one page

Two small rules keep a passage readable on its own:
the page title goes on top of each passage, and a line that ends with a
colon stays with the list it introduces.
"""

import sys
from pathlib import Path

HERE = Path(__file__).parent
PAGES = HERE / "pages"


def cut(page):
    """Cut the text of one page into passages. Returns a list of texts."""
    title, *blocks = [block.strip() for block in page.split("\n\n") if block.strip()]
    title = title.lstrip("# ")
    passages = []
    lead_in = ""
    for block in blocks:
        if block.endswith(":"):         # "Schedule C has these six entries:"
            lead_in += block + "\n"     # keep it for the block that follows
            continue
        passages.append(title + "\n" + lead_in + block)
        lead_in = ""
    if lead_in:                         # a page that ends on a colon line
        passages.append(title + "\n" + lead_in.strip())
    return passages


def load_pages(folder=PAGES):
    """Every page in a folder: {"refund-timing.md": "the text of the page"}."""
    return {path.name: path.read_text() for path in sorted(Path(folder).glob("*.md"))}


def load(folder=PAGES):
    """Every passage in a folder: {"refund-timing.md#1": "the text of the passage"}."""
    passages = {}
    for name, page in load_pages(folder).items():
        for number, text in enumerate(cut(page), start=1):
            passages[f"{name}#{number}"] = text
    return passages


def main():
    passages = load()
    if len(sys.argv) == 2:
        for source, text in passages.items():
            if source.startswith(sys.argv[1] + "#"):
                print(f"[{source}]\n{text}\n")
        return
    print(len(load_pages()), "pages cut into", len(passages), "passages")
    longest = max(passages, key=lambda source: len(passages[source]))
    print("the longest is", longest, "with", len(passages[longest].split()), "words")


if __name__ == "__main__":
    main()
