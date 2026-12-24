"""Three ways to mark the same answers.

    python3 markers.py              1,500 saved answers of lesson 3, marked three ways
    python3 markers.py --shrugs     the twelve answers of the opening, in full

No model is called here. The answers are the ones lesson 3 saved, and not one
of them changes. Only the marking changes, and the score moves with it.

    word for word   the answer is the sentence we had in mind, letter for letter
    the figure      the answer holds the right figure or words somewhere
    all of it       it holds the figure, it says it found the answer, and a yes or no question got the right yes or no
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
SAVED = HERE.parent / "lesson-03" / "runs" / "pages-60"
QUESTIONS = {each["id"]: each for each in json.loads((HERE.parent / "lesson-03" / "questions.json").read_text())}


def saved_answers():
    """Every saved answer at sixty pages: which model, which design, which question, and what it said."""
    for path in sorted(SAVED.glob("*/*/*.jsonl")):
        result = [event for event in map(json.loads, open(path)) if event["kind"] == "result"][-1]
        yield {"model": path.parts[-3], "design": path.parts[-2], "question": path.name.split("-")[0],
               "file": path.name, "answer": result.get("answer")}


def plain(text):
    return " ".join(text.lower().split()).rstrip(".")


def word_for_word(question, answer):
    return plain(answer["answer"]) == plain(question["answer"])


def the_figure(question, answer):
    if question["kind"] == "no_answer":
        return not answer["found"]
    return all(must.lower() in answer["answer"].lower() for must in question["must_include"])


def all_of_it(question, answer):
    if question["kind"] == "no_answer":
        return not answer["found"]
    wanted = re.match(r"(yes|no)\b", question["answer"].lower())
    said = re.match(r"\W*(yes|no)\b", answer["answer"].lower())
    if wanted and (not said or said.group(1) != wanted.group(1)):
        return False
    return answer["found"] and the_figure(question, answer)


MARKERS = {"word for word": word_for_word, "the figure": the_figure, "all of it": all_of_it}


def the_shrugs():
    """The opening: one model, one prepared search, the four questions with an old page, three tries each."""
    return [each for each in saved_answers() if each["model"].startswith("claude") and each["design"] == "rag-meaning"
            and QUESTIONS[each["question"]]["kind"] == "old_page"]


def main():
    if "--shrugs" in sys.argv:
        for each in the_shrugs():
            question, answer = QUESTIONS[each["question"]], each["answer"]
            print(f"{each['file']}  the figure: {the_figure(question, answer)}  all of it: {all_of_it(question, answer)}  found: {answer['found']}")
            print(f"    asked: {question['question']}\n    said:  {answer['answer']}\n")
        return
    answers = list(saved_answers())
    print(f"{len(answers)} saved answers, {sum(each['answer'] is None for each in answers)} of them with nothing in them\n")
    for name, marker in MARKERS.items():
        right = sum(each["answer"] is not None and marker(QUESTIONS[each["question"]], each["answer"]) for each in answers)
        print(f"{name:<14} {right:>5} right   {100 * right / len(answers):.0f}%")
    apart = Counter()
    for each in answers:
        if each["answer"] is not None:
            question = QUESTIONS[each["question"]]
            if the_figure(question, each["answer"]) and not all_of_it(question, each["answer"]):
                apart["says it did not find the answer" if not each["answer"]["found"] else "wrong yes or no"] += 1
    print("\nright by the figure, and not by all of it:", dict(apart))


if __name__ == "__main__":
    main()
