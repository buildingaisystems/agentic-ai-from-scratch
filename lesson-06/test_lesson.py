"""Tests that need no model.    python3 test_lesson.py"""
import json, os, threading, unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import ask as model
import party
import score
import second_look


class Headlines(unittest.TestCase):
    def test_length(self):
        self.assertEqual(score.right(["x" * 26, "y" * 27, "z" * 30, "w" * 31]), ["y" * 27, "z" * 30])

    def test_a_word_three_times_is_too_often(self):
        three = ["Chairs, covered for ten years", "Tables, covered for ten days!", "Benches covered for a decade."]
        self.assertEqual(score.right(three), [])
        self.assertEqual(len(score.right(three[:2])), 2)

    def test_numbers_and_stars_in_front_do_not_count(self):
        self.assertEqual(score.lines("1. One\n- Two\n**Three**\n\n"), ["One", "Two", "Three"])

    def test_the_saved_try_from_the_video(self):
        run = json.loads(Path("runs/headlines/gpt-small-1.json").read_text(encoding="utf-8"))
        self.assertEqual([len(score.right(score.lines(run[k]))) for k in ("one", "pair", "again1", "again")], [0, 0, 0, 10])


class Party(unittest.TestCase):
    def test_three_dinners_work(self):
        self.assertEqual([f + p for f in "ABC" for p in "ABC" if party.fits(f, p)], ["AC", "BC", "CB"])


class Inbox(unittest.TestCase):
    def test_it_reads_before_it_sends(self):
        second_look.inbox.append("one without cheese")
        self.assertEqual(second_look.checkout()["notes"], ["one without cheese"])
        self.assertEqual(second_look.inbox, [])


class LocalModel(unittest.TestCase):
    def test_the_prompt_goes_out_and_the_reply_comes_back(self):
        got = {}

        class Fake(BaseHTTPRequestHandler):
            def do_POST(self):
                got.update(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(200); self.end_headers()
                self.wfile.write(json.dumps({"message": {"content": " OK. It says so. \n"}}).encode())

            def log_message(self, *_):
                pass

        server = HTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close); self.addCleanup(server.shutdown)
        before, model.HOST = model.HOST, f"127.0.0.1:{server.server_port}"
        self.addCleanup(setattr, model, "HOST", before); self.addCleanup(os.environ.pop, "AI_APP", None)
        os.environ["AI_APP"] = "local"
        self.assertEqual(second_look.check("Yes.", "Order 5512."), "OK. It says so.")
        self.assertIn("Order 5512.", got["messages"][0]["content"])
        self.assertEqual(len(got["messages"]), 1)               # a new, empty conversation


if __name__ == "__main__":
    unittest.main()
