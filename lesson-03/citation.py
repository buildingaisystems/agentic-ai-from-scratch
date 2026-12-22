"""The citation check: what does a citation prove?

An answer comes with a source id and a line it says it copied from there.
Your code can check that claim without a model.

    python3 citation.py

It prints three answers that all carry a citation, and what the check
says about each one:

    line found       the quoted line is in the cited source
    line not found   the source exists, but the line is not in it
    old version      the source is a policy version that is no longer current
    no such source   there is no page or passage with that id

"line found" does not mean the answer is right. It means the quote is real.
"""

import re

import passages


def current_versions(register):
    """Read the policy register: {"refund-policy": 8, "shipping-policy": 5, ...}."""
    current = {}
    for row in register.splitlines():
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        if len(cells) == 3 and cells[1].isdigit():
            current[cells[0].lower().replace(" ", "-")] = int(cells[1])
    return current


def tidy(text):
    """Lower case, single spaces, no quote marks around it. A copy may differ in these."""
    return " ".join(text.lower().split()).strip("\"'` ")


def check(source, line, texts, current):
    """Check one citation. texts holds every page and every passage by its id."""
    if source not in texts:
        return "no such source"
    version = re.fullmatch(r"(.+)-v(\d+)\.md", source.split("#")[0])
    if version and current.get(version[1]) != int(version[2]):
        return "old version"            # the register does not list it as current
    if len(tidy(line)) >= 8 and tidy(line) in tidy(texts[source]):
        return "line found"
    return "line not found"             # also when the line is only a word or two


def load_texts(folder=passages.PAGES):
    """Everything a citation can point at: whole pages and passages."""
    pages = passages.load_pages(folder)
    register = pages.get("policy-register.md", "")       # your own pages may have no register
    return {**pages, **passages.load(folder)}, current_versions(register)


def main():
    texts, current = load_texts()
    print("current versions:", current)
    examples = [
        ("shipping-policy-v5.md#2", "Standard shipping is free on an order total of $58.40 or more."),
        ("shipping-policy-v5.md#2", "Standard shipping is free on an order total of $60.00 or more."),
        ("shipping-policy-v4.md#2", "Standard shipping is free on an order total of $75.00 or more."),
    ]
    for source, line in examples:
        print(f"\n  source: {source}\n  line:   {line}\n  check:  {check(source, line, texts, current)}")


if __name__ == "__main__":
    main()
