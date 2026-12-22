"""Prove that a grown help centre did not change any answer.

grow.py adds hundreds of pages around the sixty real ones. The questions
must keep the same right answers afterwards, or the comparison between 60,
600 and 6,000 pages means nothing. This file is the proof. It needs no model.

    python3 check_grown.py                  check grown/600 and grown/6000
    python3 check_grown.py grown/600        check one folder

What an added page must never do:

    hold a figure that the grader looks for ("8 days", also inside "18 days")
    hold one of the sixteen lines that support an answer
    answer one of the four questions that have no answer
    use a word that leads to a real answer page (money, approver, schedule, ...)
    name a real product or one of the eight real shipping regions
    carry two items of the same real list
    be a version of a policy that the register does not know

And the grown folder must still hold the sixty real pages, unchanged,
with every row of the real policy register as it was.
"""

import re
import sys
from pathlib import Path

import citation
import grade
import passages

HERE = Path(__file__).parent
QUESTIONS = grade.load_questions()
REAL = passages.load_pages()
REAL_CURRENT = citation.current_versions(REAL["policy-register.md"])

# The grader's own test is "this text is somewhere in the answer", so the same test is used here.
FIGURES = [must.lower() for question in QUESTIONS if question["kind"] not in ("list", "no_answer")
           for must in question["must_include"]]
LINES = [question["line"].lower() for question in QUESTIONS if question["line"]]
LISTS = {question["id"]: [must.lower() for must in question["must_include"]]
         for question in QUESTIONS if question["kind"] == "list"}

WORDS = re.compile(r"\b(money|approvers?|schedul\w*|appendi\w*|checklists?|reds?)\b")
NAMES = re.compile(r"\b(heron|dune|sorrel|alder|linden|japan|brazil|india|canada|australia|"
                   r"united states|united kingdom|european union)\b")
PHRASES = ["cannot be returned", "does not cover", "not covered", "duty manager", "red list",
           "out-of-warranty", "out of warranty", "charged twice", "duplicate charge", "billed double",
           "locked out", "failed sign-in", "never showed up"]
EVERYWHERE = ["every region", "all regions", "any region", "every country", "all countries",
              "everywhere", "worldwide", "all other", "all our", "every product", "all products"]
A_TIME = re.compile(r"\d+ (working )?(days?|hours?|weeks?|months?|minutes?)")


def problems(name, text):
    """Everything that is wrong with one added page. An empty list means it is fine."""
    found = []
    low = text.lower()
    if not text.isascii():
        found.append("a character that is not plain ASCII")
    if not text.startswith("# ") or text.split("\n")[1] != "":
        found.append("no title line")
    found += [f"the figure {figure!r}" for figure in FIGURES if figure in low]
    found += [f"the supporting line {line!r}" for line in LINES if line in low]
    found += [f"the word {word!r}" for word in WORDS.findall(low) if isinstance(word, str)]
    found += [f"the real name {word!r}" for word in NAMES.findall(low)]
    found += [f"the phrase {phrase!r}" for phrase in PHRASES if phrase in low]
    for question_id, items in LISTS.items():
        held = [item for item in items if item in low]
        if len(held) > 1:
            found.append(f"{len(held)} items of the list in {question_id}: {held}")
    if "goodwill" in low and name != "goodwill-credit-policy-v1.md":
        found.append("the word 'goodwill'")
    for line in low.splitlines():
        if "goodwill" in line and ("year" in line or "per customer" in line):
            found.append("a number of goodwill credits per year (q20)")
        if "gift card" in line and ("valid" in line or "month" in line):
            found.append("how long a gift card is valid (q16)")
        if "express" in line and any(phrase in line for phrase in EVERYWHERE):
            found.append("an express rule for every region (q17)")
        if "battery" in line and any(phrase in line for phrase in EVERYWHERE):
            found.append("a battery rule for every product (q18)")
        if "refund" in line and A_TIME.search(line):
            found.append("how fast a refund is paid (q05, q06, q07)")
        if ("lost" in line or "missing" in line) and A_TIME.search(line):
            found.append("when an order counts as lost (q06)")
        if "repair" in line and A_TIME.search(line) and "warranty" in line:
            found.append("how long a repair takes (q19)")
    return found


def check_folder(folder, size):
    """Everything that is wrong with one grown folder."""
    found = []
    pages = passages.load_pages(folder)
    if len(pages) != size:
        found.append(f"{len(pages)} pages, expected {size}")

    for name, text in REAL.items():             # the sixty real pages are still there
        if name == "policy-register.md":
            continue
        if pages.get(name) != text:
            found.append(f"{name}: the real page is missing or was changed")

    register = pages.get("policy-register.md", "")
    real_rows = [row for row in REAL["policy-register.md"].splitlines() if row.startswith("|")]
    if [row for row in register.splitlines() if row.startswith("|")][:len(real_rows)] != real_rows:
        found.append("policy-register.md: a real row was changed or moved")
    if not register.endswith(REAL["policy-register.md"].split("\n\n")[-1]):
        found.append("policy-register.md: the last line was changed")
    current = citation.current_versions(register)
    if len(current) != register.count("\n|") - 2:      # every row but the two heading rows
        found.append("policy-register.md: two rows for one policy, or a row that cannot be read")

    for name, text in pages.items():
        if name in REAL:
            continue
        found += [f"{name}: {problem}" for problem in problems(name, text)]
        version = re.fullmatch(r"(.+)-v(\d+)\.md", name)
        if not version:
            continue
        policy, number = version[1], int(version[2])
        if policy not in current:
            found.append(f"{name}: a policy version with no row in the register")
        elif number > current[policy]:
            found.append(f"{name}: newer than the version the register calls current")
        elif policy in REAL_CURRENT and number >= REAL_CURRENT[policy] - 1:
            found.append(f"{name}: takes the place of a real policy page")
        elif f"{policy}-v{current[policy]}.md" not in pages:
            found.append(f"{name}: the current version of this policy has no page")

    everything = "\n".join(pages.values()).lower()       # each supporting line is still on one page only
    for question in QUESTIONS:
        if question["line"] and everything.count(question["line"].lower()) != 1:
            found.append(f"{question['id']}: its supporting line is on more than one page")
    return found, len(pages)


def main():
    folders = [Path(arg) for arg in sys.argv[1:]] or [HERE / "grown" / "600", HERE / "grown" / "6000"]
    failed = False
    for folder in folders:
        found, count = check_folder(folder / "pages", int(folder.name))
        print(f"{folder}: {count} pages, {len(found)} problems")
        for problem in found[:20]:
            print("   ", problem)
        failed = failed or bool(found)
    if failed:
        raise SystemExit("The grown help centre must not be used: fix grow.py and build it again.")
    print("All added pages pass.")


if __name__ == "__main__":
    main()
