"""Do you need a second agent? One small program that grows through the lesson."""
from ask import ask
from papers import *


# 1. It was checked. It was still wrong.

def answer(facts):
    return ask(f"""You answer customers of a furniture shop.
Keep it to one or two short sentences.
What we know:
{facts}
Customer: {CUSTOMER}""")


CHECKER = "You check replies before a customer sees them."
STRICT = "You are a strict checker, careful and hard to please."


def check(reply, facts, who=CHECKER):
    return ask(f"""{who}
Start with OK or WRONG, then say why in one sentence.
What we know:
{facts}
Customer: {CUSTOMER}
Reply: {reply}""")


# 2. Was it the second agent, or just the second look?

def write(draft="", note="Look at it again. "):
    again = f"\n\nYour first try:\n{draft}\n\n{note}Write the ten headlines again."
    return ask(f"{SHOP}\n\n{JOB}" + (again if draft else ""))


def critic(draft):
    return ask(f"""{SHOP}

{JOB}

Another agent wrote these:
{draft}

Check them against the rules. Say which headlines break a rule and how. Do not write new ones.""")


# 3. Two right answers that do not fit.

def choose_place():
    return ask(f"""You choose the place for a party. Another agent chooses the food.
{PARTY}
Places:
{PLACES}
Choose one. Say why in one or two short sentences.
Last line: CHOICE: A, B or C""")


def choose_food(place=""):
    chosen = f"The place that was chosen:\n{place}\n" if place else ""
    return ask(f"""You choose the food for a party. Another agent chooses the place.
{PARTY}
{chosen}Menus:
{MENUS}
Choose one. Say why in one or two short sentences.
Last line: CHOICE: A, B or C""")


# 4. It was sent. It was not read.

inbox = []
order = {"pizza": "4 margherita", "notes": []}


def checkout():
    while inbox:                         # new: read everything first
        order["notes"].append(inbox.pop(0))
    return order


if __name__ == "__main__":
    reply = answer(ORDER)
    print(reply)
    print(check(reply, ORDER))
