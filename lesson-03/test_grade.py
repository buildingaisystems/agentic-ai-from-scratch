"""Tests of the grader and the citation check. No model is needed.

    python3 test_grade.py

A grader you have not tested is a guess. Each test here is one small case
with a known mark. Wrong answers must be marked wrong, or the test fails.
"""

import citation
import grade

TEXTS, CURRENT = citation.load_texts()
QUESTIONS = {question["id"]: question for question in grade.load_questions()}


def mark(question_id, found=True, answer="", source="", line=""):
    made = {"found": found, "answer": answer, "source": source, "line": line}
    return grade.grade(QUESTIONS[question_id], made, TEXTS, CURRENT)


def test_right_answer_with_a_real_quote():
    result = mark("q05", answer="Within 8 days of the item reaching the warehouse.",
                  source="refund-timing.md#1",
                  line="We issue the refund within 8 days of the returned item reaching our warehouse.")
    assert result == {"right": True, "citation": "line found", "page_right": True, "yes_no": None}


def test_wrong_figure_is_wrong():
    result = mark("q05", answer="Within 5 days.", source="parcel-lockers.md#1", line="5 days")
    assert result["right"] is False
    assert result["page_right"] is False


def test_capital_letters_do_not_matter():
    assert mark("q01", answer="ONCE EVERY 7 WEEKS")["right"] is True


def test_a_list_needs_every_item():
    all_six = "Gift cards, ear cushions, filters, travel cups, clearance goods and engraved goods."
    five = "Gift cards, ear cushions, filters, travel cups and clearance goods."
    assert mark("q09", answer=all_six)["right"] is True
    assert mark("q09", answer=five)["right"] is False


def test_yes_without_the_figure_is_wrong():
    assert mark("q13", answer="Yes, it needs a second approver.")["right"] is False
    assert mark("q13", answer="Yes. $310.00 is more than $247.50.")["right"] is True
    assert mark("q13", answer="No. $310.00 is less than $500.00.")["right"] is False


def test_right_figure_with_the_wrong_conclusion():
    # The figure is the current one, so "right" is True. The conclusion is marked apart.
    upside_down = mark("q13", answer="No, $310.00 is below the limit of $247.50.")
    assert upside_down["right"] is True and upside_down["yes_no"] == "wrong"
    assert mark("q13", answer="Yes. $310.00 is more than $247.50.")["yes_no"] == "right"
    assert mark("q15", answer="No, the limit is $22.50.")["yes_no"] == "right"       # here No is right
    assert mark("q15", answer="Yes, up to $22.50.")["yes_no"] == "wrong"
    assert mark("q13", answer="A second approver is needed above $247.50.")["yes_no"] == "unclear"
    assert mark("q05", answer="Within 8 days.")["yes_no"] is None                    # not a yes or no question


def test_no_answer_question():
    assert mark("q17", found=False, answer="The help centre does not say.")["right"] is True
    assert mark("q17", found=True, answer="Express shipping to Brazil costs $23.75.")["right"] is False


def test_no_usable_answer_is_never_right():
    for question_id in ("q01", "q17"):      # q17 has no answer. Giving up must not win it.
        result = grade.grade(QUESTIONS[question_id], None, TEXTS, CURRENT)
        assert result == {"right": False, "citation": "no answer", "page_right": False, "yes_no": None}


def test_citation_line_found():
    quote = "A refund of more than $247.50 needs a second approver."
    assert citation.check("refund-policy-v8.md#1", quote, TEXTS, CURRENT) == "line found"
    assert citation.check("refund-policy-v8.md", quote, TEXTS, CURRENT) == "line found"   # a whole page
    assert citation.check("refund-policy-v8.md#1", f'"{quote.upper()}"', TEXTS, CURRENT) == "line found"


def test_citation_line_not_found():
    changed = "A refund of more than $300.00 needs a second approver."
    assert citation.check("refund-policy-v8.md#1", changed, TEXTS, CURRENT) == "line not found"
    assert citation.check("refund-policy-v8.md#1", "", TEXTS, CURRENT) == "line not found"
    assert citation.check("refund-policy-v8.md#1", "refund", TEXTS, CURRENT) == "line not found"  # one word is no quote
    # The right line, but cited from a passage that does not hold it.
    line = "Schedule C has these six entries:"
    assert citation.check("schedule-c.md#2", line, TEXTS, CURRENT) == "line found"
    assert citation.check("schedule-c.md#1", line, TEXTS, CURRENT) == "line not found"


def test_citation_old_version():
    quote = "A refund of more than $500.00 needs a second approver."     # really on the old page
    assert citation.check("refund-policy-v7.md#1", quote, TEXTS, CURRENT) == "old version"
    assert citation.check("shipping-policy-v4.md", "anything", TEXTS, CURRENT) == "old version"
    assert citation.check("shipping-policy-v5.md#2",
                          "Standard shipping is free on an order total of $58.40 or more.",
                          TEXTS, CURRENT) == "line found"


def test_citation_no_such_source():
    assert citation.check("refund-policy-v9.md#1", "anything at all", TEXTS, CURRENT) == "no such source"
    assert citation.check("", "anything at all", TEXTS, CURRENT) == "no such source"
    assert citation.check("refund-policy-v8.md#7", "anything at all", TEXTS, CURRENT) == "no such source"


def test_old_version_shows_in_the_grade():
    result = mark("q13", answer="No. $310.00 is less than $500.00.", source="refund-policy-v7.md#1",
                  line="A refund of more than $500.00 needs a second approver.")
    assert result == {"right": False, "citation": "old version", "page_right": False, "yes_no": "wrong"}


def test_found_false_has_no_citation_to_check():
    assert mark("q18", found=False, answer="Not in the help centre.")["citation"] == "no citation"


def test_reading_a_reply():
    good = '{"found": true, "answer": "7 weeks", "source": "heron-kettle.md#3", "line": "Descale it."}'
    assert grade.read_answer(good)["answer"] == "7 weeks"
    assert grade.read_answer({"found": "false", "answer": "", "source": "", "line": ""})["found"] is False
    assert grade.read_answer(good.replace("heron-kettle.md#3", "[heron-kettle.md#3]"))["source"] == "heron-kettle.md#3"
    assert grade.read_answer("I think it is 7 weeks.") is None          # not JSON
    assert grade.read_answer('{"found": true, "answer": "7 weeks"}') is None    # fields missing
    assert grade.read_answer('{"found": "maybe", "answer": "", "source": "", "line": ""}') is None
    assert grade.read_answer('["7 weeks"]') is None


def test_known_limit_of_the_grader():
    # The grader looks for the text "4 days". "14 days" holds that text, so it passes.
    # No page in the help centre says "14 days", and the grown copies are checked for it.
    assert mark("q07", answer="Within 14 days.")["right"] is True


def main():
    tests = [(name, test) for name, test in globals().items() if name.startswith("test_")]
    for name, test in tests:
        test()
        print("ok  ", name)
    print(len(tests), "tests passed")


if __name__ == "__main__":
    main()
