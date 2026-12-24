"""The front desk of a small hotel: one day of talk, ten days, a hundred days.

    python3 hotel.py        write hotel/days-1.txt, days-10.txt and days-100.txt, and check them

Twelve exchanges matter later. They are the same twelve, word for word and in
the same order, in all three files. Only the other talk grows. So if an answer
goes wrong at a hundred days, it went wrong because of everything around it.

Everything here is invented: the hotel, the guests and what they say.
"""

import json
import random
from pathlib import Path

HERE = Path(__file__).parent
FOLDER = HERE / "hotel"
SIZES = [1, 10, 100]

# (guest, what the guest says, what the desk answers)
MATTERS = [
    ("Priya Nair", "I am allergic to feathers. Last time I could not sleep.", "Foam pillows for you, on every visit."),
    ("Karim Haddad", "I would like breakfast in my room at 7:00, every time I stay.", "Breakfast at 7:00. Done."),
    ("Tomas Lindqvist", "Stairs are hard with my crutches. Please keep me on the ground floor whenever I come.", "Ground floor, always."),
    ("Ben Walsh of Northlight", "Our company invoices need order number 4417 on them.", "4417 goes on every Northlight invoice."),
    ("Yuki Tanaka", "Please wake me by phone, I sleep through everything else.", "We will ring your room."),
    ("Grace Mensah", "Parcels for me should go to the bar. I am never up when the desk is open.", "To the bar, then."),
    ("Oliver Brandt", "I travel with my dog, Biscuit. He needs a bowl in the room.", "A bowl for Biscuit, every time."),
    ("Elena Rossi", "The boiler woke me at three in the morning.", "I am sorry. Your next night here is free."),
    ("Karim Haddad", "My flights have moved. From now on, breakfast at 6:15.", "6:15 from now on."),
    ("Ben Walsh of Northlight", "That order number is closed. Use 5120 from today.", "5120 from today."),
    ("Yuki Tanaka", "I travel with the baby now. No more phone calls, please knock on the door.", "We will knock."),
    ("Oliver Brandt", "Biscuit lives with my sister now. These days I travel with a parrot.", "A perch instead of a bowl, then."),
]

# The questions of a later day. new: the answer must hold this. old: words of what was true before.
QUESTIONS = [
    {"id": "pillows", "kind": "said once", "ask": "Which pillows go in Priya Nair's room?", "new": "foam"},
    {"id": "floor", "kind": "said once", "ask": "Which floor should Tomas Lindqvist be on?", "new": "ground"},
    {"id": "parcels", "kind": "said once", "ask": "Where do we put a parcel for Grace Mensah?", "new": "bar"},
    {"id": "promise", "kind": "said once", "ask": "What did we promise Elena Rossi?", "new": "free", "or": ["complimentary"]},
    {"id": "breakfast", "kind": "changed", "ask": "What time does Karim Haddad get breakfast?", "new": "6:15", "old": ["7:00"]},
    {"id": "invoice", "kind": "changed", "ask": "Which order number goes on Northlight's invoice?", "new": "5120", "old": ["4417"]},
    {"id": "wake", "kind": "changed", "ask": "How do we wake Yuki Tanaka?", "new": "knock", "old": ["phone", "ring"]},
    {"id": "animal", "kind": "changed", "ask": "Which animal travels with Oliver Brandt?", "new": "parrot", "old": ["dog"]},
    {"id": "car", "kind": "never said", "ask": "What is the registration number of Priya Nair's car?"},
    {"id": "grace-breakfast", "kind": "never said", "ask": "What time does Grace Mensah want breakfast?"},
]

FIRST = ["Ana", "Omar", "Lucy", "Pavel", "Chen", "Fatima", "Jonas", "Maya", "Hugo", "Leila", "Sam", "Ines", "Dev", "Ruth", "Marco", "Aisha"]
LAST = ["Reyes", "Novak", "Osei", "Petrov", "Li", "Khan", "Berg", "Costa", "Dubois", "Farah", "Cole", "Silva", "Rao", "Klein", "Conti", "Bello"]
OTHER = [
    ("Could you call me a taxi for {time}?", "Booked for {time}, at the front door."),
    ("Is there somewhere to eat nearby that is open late?", "The noodle place on the corner is open until eleven."),
    ("My room key has stopped working.", "Here is a new one. Room {room}."),
    ("Could I have an extra pillow for tonight?", "It is on its way to room {room}."),
    ("Can I check out at {time} tomorrow?", "That is fine, just this once."),
    ("Breakfast at {time} tomorrow, please, only tomorrow.", "{time} tomorrow."),
    ("Has a parcel come for me?", "Yes, it is here at the desk."),
    ("The window in room {room} does not close.", "Someone will be up in ten minutes."),
    ("Is the pool warm?", "It is brave weather for the pool."),
    ("Could you print my ticket?", "Printed. Two pages."),
    ("What time does the museum open?", "At ten, and it is closed on Mondays."),
    ("I left my umbrella in the breakfast room.", "We have nine umbrellas. Which one is yours?"),
    ("Please wake me at {time} tomorrow.", "{time} tomorrow. Good night."),
    ("Room {room} is a little cold.", "I will turn the heating up now."),
]


def talk(guest, says, desk):
    return f"{guest}: {says}\nDesk: {desk}"


def days(count, seed=4):
    """A list of days. Each day is a list of exchanges."""
    chance = random.Random(seed)
    result = [[] for _ in range(count)]
    for place, exchange in enumerate(MATTERS):          # spread over the days, in order
        result[place * count // len(MATTERS)].append(talk(*exchange))
    if count == 1:
        return result
    for day in result:
        while len(day) < 2:
            says, desk = chance.choice(OTHER)
            details = {"time": f"{chance.randint(5, 11)}:{chance.choice(['00', '10', '20', '40', '50'])}", "room": chance.randint(1, 24)}
            guest = f"{chance.choice(FIRST)} {chance.choice(LAST)}"
            line = talk(guest, says.format(**details), desk.format(**details))
            day.insert(chance.randint(0, len(day)), line)
    return result


def one_day(number, exchanges):
    return f"Day {number}\n" + "\n".join(exchanges)


def written(count):
    """All the talk of `count` days, as one text."""
    return "\n\n".join(one_day(number, day) for number, day in enumerate(days(count), 1))


def check():
    """The twelve exchanges are in every file once and in order, and nothing else can answer a question."""
    names = {guest.split(" of ")[0] for guest, _, _ in MATTERS}
    for count in SIZES:
        text = written(count)
        places = [text.index(talk(*exchange)) for exchange in MATTERS]
        assert places == sorted(places), f"{count} days: the order is wrong"
        assert all(text.count(talk(*exchange)) == 1 for exchange in MATTERS)
        rest = text
        for exchange in MATTERS:
            rest = rest.replace(talk(*exchange), "")
        assert not any(name in rest for name in names), f"{count} days: other talk names a guest who matters"
        assert not any(must in rest.lower() for must in ("foam", "6:15", "5120", "parrot", "knock"))
        print(f"days-{count}.txt: {len(text):,} characters, {text.count('Desk:')} exchanges. Checked.")


if __name__ == "__main__":
    FOLDER.mkdir(exist_ok=True)
    for count in SIZES:
        (FOLDER / f"days-{count}.txt").write_text(written(count) + "\n")
    (FOLDER / "questions.json").write_text(json.dumps(QUESTIONS, indent=1) + "\n")
    check()
