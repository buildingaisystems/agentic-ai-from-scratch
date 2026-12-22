"""The grader: one way of marking, shared by every design.

An answer is a dictionary with four fields:

    found    True if the help centre holds the answer, False if it does not
    answer   the answer in words
    source   the id of the page or passage it relies on
    line     one line copied from that source

A run that gave no usable answer (the reply was not in this shape, or the
agent ran out of model calls) is None. None is never right.

    python3 test_grade.py      the tests of this grader

Four things are marked, and kept apart:

    right        the answer holds every string in the question's must_include.
                 For a question with no answer: found is False.
    citation     what citation.py says about the source and the line
    page_right   the cited page is the page that holds the answer
    yes_no       for a yes or no question: did the answer start with the right word?
"""

import json
import re
from pathlib import Path

import citation

HERE = Path(__file__).parent
ANSWER_FIELDS = {"found": bool, "answer": str, "source": str, "line": str}


def load_questions():
    return json.loads((HERE / "questions.json").read_text())


def read_answer(value):
    """Turn a model's reply into an answer, or None if it is not one.

    value is JSON text (from a reply) or a dictionary (from a tool request).
    """
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            return None
    if not isinstance(value, dict):
        return None
    if value.get("found") in ("true", "false"):     # small models write the word
        value = {**value, "found": value["found"] == "true"}
    for field, kind in ANSWER_FIELDS.items():
        if not isinstance(value.get(field), kind):
            return None
    answer = {field: value[field] for field in ANSWER_FIELDS}
    answer["source"] = answer["source"].strip("[] ")    # "[refund-timing.md#1]" is the same id
    return answer


def grade(question, answer, texts, current):
    """Mark one answer. texts and current come from citation.load_texts()."""
    if answer is None:
        return {"right": False, "citation": "no answer", "page_right": False, "yes_no": None}

    if question["kind"] == "no_answer":
        right = answer["found"] is False
    else:
        said = answer["answer"].lower()
        right = all(must.lower() in said for must in question["must_include"])

    if answer["found"]:
        cited = citation.check(answer["source"], answer["line"], texts, current)
    else:
        cited = "no citation"       # it said it found nothing, so there is nothing to check

    page_right = answer["found"] and answer["source"].split("#")[0] == question["page"]
    return {"right": right, "citation": cited, "page_right": page_right,
            "yes_no": yes_no(question, answer)}


def yes_no(question, answer):
    """For a yes or no question: did the answer start with the right word?

    must_include only holds the figure. "No, $310.00 is less than $247.50" has the
    right figure and the wrong conclusion, so the first word is marked on its own.
    Returns "right", "wrong", "unclear" (no yes or no at the start) or None.
    """
    expected = question["answer"].lower().split(",")[0]
    if expected not in ("yes", "no"):
        return None                 # not a yes or no question
    first = (re.findall(r"[a-z]+", answer["answer"].lower()) or [""])[0]
    if first not in ("yes", "no"):
        return "unclear"
    return "right" if first == expected else "wrong"
