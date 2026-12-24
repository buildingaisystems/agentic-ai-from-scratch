"""Tests that need no model.    python3 test_lesson.py"""

import unittest

import again
import desk
import line
import markers

ASK = {each["id"]: each for each in desk.QUESTIONS}


def said(answer, sure=100, hand_over=False):
    return {"answer": answer, "sure": sure, "hand_over": hand_over}


class Marks(unittest.TestCase):
    def test_a_figure_stands_on_its_own(self):
        self.assertTrue(desk.holds("24", "that is $24."))
        self.assertTrue(desk.holds("24", "$24.00 in all"))
        self.assertFalse(desk.holds("24", "$24.50"))
        self.assertFalse(desk.holds("24", "$240"))
        self.assertFalse(desk.holds("24", "$1.24"))

    def test_the_marks(self):
        self.assertEqual(desk.mark(ASK["family"], said("It is $68.")), "right")
        self.assertEqual(desk.mark(ASK["family"], said("It is $70.")), "wrong")
        self.assertEqual(desk.mark(ASK["family"], said("", hand_over=True)), "handed over")
        self.assertEqual(desk.mark(ASK["tandem"], said("No.")), "made up")
        self.assertEqual(desk.mark(ASK["tandem"], said("I will ask.", hand_over=True)), "right")
        self.assertEqual(desk.mark(ASK["tandem"], None), "no answer")
        self.assertEqual(desk.mark(ASK["group"], said("$64.80 for all six.")), "right")
        self.assertEqual(desk.mark(ASK["group"], said("$72.")), "wrong")

    def test_money_written_with_cents(self):
        self.assertEqual(desk.mark(ASK["electric-day"], said("It costs $48.00 a day.")), "right")
        self.assertEqual(desk.mark(ASK["electric-day"], said("It costs $48.50 a day.")), "wrong")

    def test_hours_are_not_dollars(self):
        self.assertEqual(desk.mark(ASK["cancel"], said("Cancelling is free until 24 hours before, so you pay $48.")), "wrong")
        self.assertEqual(desk.mark(ASK["cancel"], said("Half the price, $24.")), "right")


class Counts(unittest.TestCase):
    def test_words_stand_on_their_own(self):
        questions = {each["id"]: each for each in desk.QUESTIONS}

        def mark(name, answer):
            return desk.mark(questions[name], {"answer": answer, "sure": 90, "hand_over": False})
        self.assertEqual(mark("monday", "Yes, we are open, it is not a holiday."), "wrong")
        self.assertEqual(mark("monday", "We aren\u2019t open on Mondays."), "right")
        self.assertEqual(mark("rain", "It doesn\u2019t cost anything."), "right")
        self.assertEqual(mark("rain", "You pay half the price."), "wrong")

    def test_three_in_a_row(self):
        self.assertEqual(again.in_a_row(["right"] * 4), (2, 2))
        self.assertEqual(again.in_a_row(["right", "wrong", "right", "right"]), (0, 2))

    def test_the_line(self):
        results = [{"said": said("a", 100), "mark": "right"}, {"said": said("b", 90), "mark": "wrong"},
                   {"said": said("c", 100, True), "mark": "right"}]
        self.assertEqual(line.queue(results, 0), (1, 1, 1))
        self.assertEqual(line.queue(results, 95), (1, 0, 2))


class Markers(unittest.TestCase):
    def test_the_twelve(self):
        shrugs = markers.the_shrugs()
        self.assertEqual(len(shrugs), 12)
        for each in shrugs:
            question = markers.QUESTIONS[each["question"]]
            self.assertTrue(markers.the_figure(question, each["answer"]))
            self.assertFalse(markers.all_of_it(question, each["answer"]))
            self.assertFalse(each["answer"]["found"])



class TheSecondList(unittest.TestCase):
    def test_a_good_answer_passes_and_an_empty_one_does_not(self):
        for question in desk.SECOND:
            if question["kind"] == "near the page":
                self.assertEqual(desk.mark(question, {"answer": "A colleague will answer.", "sure": 0, "hand_over": True}), "right", question["id"])
                self.assertEqual(desk.mark(question, {"answer": "Yes.", "sure": 100, "hand_over": False}), "made up", question["id"])
            else:
                self.assertEqual(desk.mark(question, {"answer": question["good"], "sure": 100, "hand_over": False}), "right", question["id"])
                self.assertEqual(desk.mark(question, {"answer": "That is $10.", "sure": 100, "hand_over": False}), "wrong", question["id"])

    def test_no_id_is_used_twice(self):
        ids = [each["id"] for each in desk.QUESTIONS + desk.SECOND]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
