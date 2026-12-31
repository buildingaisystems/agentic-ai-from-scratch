"""Chapter 4, one evening with a clock. No model. `python clock.py` sends without looking, `python clock.py look` reads first."""
import sys
from second_look import checkout, inbox, order

LOOK = "look" in sys.argv

print("18:02  the order is started")
inbox.append("one without cheese")
print("18:03  a message arrives: one without cheese")
sent = checkout() if LOOK else order
print("18:04  the order leaves:", sent)
print("18:05  the inbox:", inbox or "empty")
