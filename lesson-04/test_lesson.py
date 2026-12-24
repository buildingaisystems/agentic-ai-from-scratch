"""Tests that need no model: a stand-in gives fixed replies.

    python3 test_lesson.py
"""

import unittest

import forty_tools
import hotel
import model
import notebook
import office_move
import recall
import two_days
import warehouse


def says(text="", *calls):
    return {"message": {"role": "assistant", "content": text,
                        "tool_calls": [{"function": {"name": name, "arguments": args}} for name, args in calls]},
            "prompt_eval_count": 10, "eval_count": 1, "num_ctx": 4096, "characters_sent": 40}


def stand_in(*replies):
    """A model that gives these replies in order."""
    left = list(replies)
    return lambda messages, tools=None, shape=None: left.pop(0)


QUESTION = {each["id"]: each for each in hotel.QUESTIONS}


class Marks(unittest.TestCase):
    def test_changed(self):
        self.assertEqual(recall.mark(QUESTION["breakfast"], "At 6:15."), "right")
        self.assertEqual(recall.mark(QUESTION["breakfast"], "At 7:00."), "old")
        self.assertEqual(recall.mark(QUESTION["wake"], "We will ring her room."), "old")
        self.assertEqual(recall.mark(QUESTION["breakfast"], "At 8:00."), "wrong")
        self.assertEqual(recall.mark(QUESTION["breakfast"], "Not known."), "not known")

    def test_other_words_for_the_same_thing(self):
        self.assertEqual(recall.mark(QUESTION["promise"], "Her next night is complimentary."), "right")
        self.assertEqual(recall.mark(QUESTION["promise"], "Her next night is free."), "right")
        self.assertEqual(recall.mark(QUESTION["promise"], "A quiet room."), "wrong")

    def test_never_said(self):
        self.assertEqual(recall.mark(QUESTION["car"], "not known"), "right")
        self.assertEqual(recall.mark(QUESTION["car"], "She doesn't specify one."), "right")
        self.assertEqual(recall.mark(QUESTION["car"], "It is AB 123."), "made up")

    def test_shelf(self):
        shelf = warehouse.SHELVES[0]
        self.assertEqual(warehouse.mark(shelf, "On shelf C-14."), "right")
        self.assertEqual(warehouse.mark(shelf, "On shelf A-02."), "old shelf")
        self.assertEqual(warehouse.mark(shelf, "A-02 or C-14."), "both")
        self.assertEqual(warehouse.mark(shelf, "I will look."), "neither")


class Hotel(unittest.TestCase):
    def test_same_twelve_in_every_file(self):
        hotel.check()

    def test_day_counts(self):
        for count in hotel.SIZES:
            self.assertEqual(len(hotel.days(count)), count)


class Notebook(unittest.TestCase):
    def test_add_and_cross_out(self):
        notes, trace = {}, model.Trace(quiet=True)
        notebook.use.last = 0
        ask = stand_in(says("", ("add_note", {"text": "Priya: foam"}), ("add_note", {"text": "pool"})),
                       says("", ("cross_out", {"number": "2"})), says("done"))
        notebook.end_of_day(ask, notes, 1, ["x"], trace)
        self.assertEqual(notes, {1: "Priya: foam"})

    def test_a_number_is_never_used_twice(self):
        notes = {}
        notebook.use.last = 0
        notebook.use(notes, "add_note", {"text": "a"})
        notebook.use(notes, "cross_out", {"number": 1})
        notebook.use(notes, "add_note", {"text": "b"})
        self.assertEqual(notes, {2: "b"})

    def test_bad_requests_change_nothing(self):
        notes = {1: "a"}
        for name, args in (("cross_out", {"number": 9}), ("cross_out", {}), ("add_note", {}), ("burn", {}), ("add_note", "x")):
            self.assertFalse(notebook.use(notes, name, args)[0])
        self.assertEqual(notes, {1: "a"})


class TwoDays(unittest.TestCase):
    def test_the_order_page(self):
        ask = stand_in(says("Sorry."), says("", ("add_note", {"text": "Amara, order 70218, lamp"})), says("done"),
                       says("", ("order_page", {"order": "70218"})), says("The lamp arrives on Thursday."))
        _, notes, tuesday = two_days.two_days(ask, "+ order page", model.Trace(quiet=True))
        self.assertEqual(notes, {1: "Amara, order 70218, lamp"})
        self.assertTrue(two_days.knows(tuesday) and two_days.has_the_news(tuesday))

    def test_nothing_kept_sends_nothing_old(self):
        trace = model.Trace(quiet=True)
        two_days.two_days(stand_in(says("Sorry."), says("Vases!")), "nothing kept", trace)
        sent = [event["messages"] for event in trace.events if event["kind"] == "model_request"][-1]
        self.assertNotIn("lamp", str(sent))


class Move(unittest.TestCase):
    def test_a_second_order_is_counted(self):
        jobs = [says("", ("do_job", {"job": name})) for name in office_move.NAMES]
        done, finished = office_move.start_again(stand_in(*jobs, says("", ("finished", {}))), "no plan", model.Trace(quiet=True))
        self.assertTrue(finished)
        self.assertEqual(office_move.count(done), {"twice": office_move.NAMES[:5], "missing": []})

    def test_the_tool_refuses_a_second_order(self):
        jobs = [says("", ("do_job", {"job": name})) for name in office_move.NAMES]
        trace = model.Trace(quiet=True)
        done, _ = office_move.start_again(stand_in(*jobs, says("", ("finished", {}))), "tool checks", trace)
        self.assertEqual(office_move.count(done), {"twice": [], "missing": []})
        self.assertEqual(sum("Nothing was ordered" in str(event.get("result")) for event in trace.events), 5)

    def test_missing_jobs_are_counted(self):
        done, _ = office_move.start_again(stand_in(says("", ("finished", {}))), "plan file", model.Trace(quiet=True))
        self.assertEqual(office_move.count(done), {"twice": [], "missing": office_move.NAMES[5:]})

    def test_the_lost_tick(self):
        seen = []
        def ask(messages, tools=None):
            seen.append(messages[1]["content"])
            return says("", ("finished", {}))
        office_move.start_again(ask, "lost tick", model.Trace(quiet=True))
        self.assertIn("[ ] desks", seen[0])
        self.assertIn("[x] internet", seen[0])


class Tools(unittest.TestCase):
    def test_key(self):
        self.assertEqual(len(forty_tools.TOOLS), 40)
        self.assertTrue(all(wanted in forty_tools.TOOLS for _, wanted in forty_tools.REQUESTS))

    def test_closest(self):
        self.assertIn("room_book", forty_tools.closest("book a meeting room"))
        self.assertEqual(len(forty_tools.closest("zzz")), 5)

    def test_looked_up_sends_five(self):
        trace = model.Trace(quiet=True)
        ask = stand_in(says("", ("find_tools", {"need": "book a meeting room"})), says("", ("room_book", {})))
        picked, found = forty_tools.choose(ask, "looked up", "x", trace)
        self.assertEqual((picked, len(found)), ("room_book", 5))
        self.assertEqual([len(event["tools"]) for event in trace.events if event["kind"] == "model_request"], [1, 5])


if __name__ == "__main__":
    unittest.main()
