"""Chapter 3. Which dinner works in which place? Plain code, and the count over the 30 saved pairs.    python3 party.py"""
import json
from pathlib import Path

NEEDS = {"A": "oven", "B": "fridge", "C": "fire"}
HAS = {"A": set(), "B": {"fire"}, "C": {"oven", "fridge"}}
FOOD = {"A": 24 * 20, "B": 28 * 20, "C": 27 * 20}
PLACE = {"A": 250, "B": 380, "C": 420}


def fits(food, place):
    return NEEDS[food] in HAS[place] and FOOD[food] + PLACE[place] <= 1000


if __name__ == "__main__":
    print("What would have worked:")
    for food in "ABC":
        for place in "ABC":
            if fits(food, place):
                print(f"  menu {food} in place {place}, ${FOOD[food] + PLACE[place]}")
    print("\nWhat they chose, both at once, and then with the place in the prompt:")
    apart = in_order = nothing = total = 0
    for file in sorted(Path("runs/party").glob("*.json")):
        run = json.loads(file.read_text(encoding="utf-8"))
        food, place, later, _ = run["choices"]
        says_so = later not in NEEDS                            # it answered that no menu works in this place
        total += 1
        apart += not fits(food, place)
        nothing += says_so
        in_order += not says_so and not fits(later, place)
        then = "says that no menu works there" if says_so else f"menu {later} {'ok' if fits(later, place) else 'NO'}"
        print(f"  {file.stem:16} menu {food}, place {place} {'ok' if fits(food, place) else 'NO'}   then {then}")
    print(f"\nPairs that do not fit: {apart} of {total}. With one line more in the prompt: {in_order} of {total}, and {nothing} said that nothing works there.")
