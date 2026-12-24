"""Forty tools on a small desk.

    python3 forty_tools.py                      both ways, on a local model, all the requests
    python3 forty_tools.py --model qwen2.5:7b   pick the model
    python3 forty_tools.py --desk               only count what the forty descriptions weigh

An assistant for an office has forty tools. The model reads the description of
every tool in front of it, on every call, before it reads the request.

    all on the desk     all forty descriptions are sent with every call
    looked up           one tool is sent: find_tools. The model says what it needs, your code
                        finds the five closest descriptions by their words, and only those are sent

The answer key was written before the first run. Only the choice of the tool is marked.
"""

import argparse
import re

import model
from model import tool

TEXT = {"type": "string"}
LIST = [
    ("calendar_create_event", "Put a new meeting or event in the calendar.", ["title", "when"]),
    ("calendar_move_event", "Move an event that is already in the calendar to another time.", ["event", "when"]),
    ("calendar_cancel_event", "Cancel an event in the calendar and tell the people invited.", ["event"]),
    ("calendar_find_free_time", "Find a time when several people are all free.", ["people"]),
    ("room_book", "Book a meeting room.", ["room", "when"]),
    ("room_release", "Give back a meeting room that was booked.", ["room", "when"]),
    ("room_report_fault", "Report something broken in a meeting room.", ["room", "fault"]),
    ("mail_send", "Send an email to someone.", ["to", "text"]),
    ("mail_search", "Search old emails for a word or a sender.", ["query"]),
    ("mail_out_of_office", "Turn on an automatic out of office reply.", ["until"]),
    ("chat_message_person", "Send a chat message to one person.", ["person", "text"]),
    ("chat_message_channel", "Post a chat message to a whole channel.", ["channel", "text"]),
    ("travel_book_train", "Book a train ticket.", ["from_city", "to_city", "when"]),
    ("travel_book_hotel", "Book a hotel for a work trip.", ["city", "when"]),
    ("travel_cancel_trip", "Cancel a trip that is already booked.", ["trip"]),
    ("travel_policy", "Read the travel policy: what the company pays for.", ["question"]),
    ("expense_submit", "Submit a receipt so that the money is paid back.", ["amount", "what"]),
    ("expense_status", "See whether a submitted receipt has been paid back yet.", ["what"]),
    ("invoice_create", "Write a new invoice to a customer.", ["customer", "amount"]),
    ("invoice_status", "See whether a customer has paid an invoice.", ["customer"]),
    ("invoice_remind", "Send a payment reminder to a customer who is late.", ["customer"]),
    ("leave_request", "Ask for days off.", ["first_day", "last_day"]),
    ("leave_balance", "See how many days off someone has left.", ["person"]),
    ("leave_report_sick", "Report that someone is ill today and not at work.", ["person"]),
    ("payslip_download", "Get a payslip for one month.", ["month"]),
    ("contract_find", "Find a signed contract with a customer or supplier.", ["name"]),
    ("it_open_ticket", "Ask the computer help desk to fix a problem.", ["problem"]),
    ("it_ticket_status", "See what is happening with a help desk ticket.", ["ticket"]),
    ("it_reset_password", "Reset a forgotten password.", ["system"]),
    ("it_request_laptop", "Ask for a new laptop or other equipment.", ["item"]),
    ("supplies_order", "Order office supplies such as paper and pens.", ["item"]),
    ("supplies_stock", "See how much of an office supply is left in the cupboard.", ["item"]),
    ("visitor_register", "Tell reception that a visitor is coming.", ["name", "when"]),
    ("parcel_send", "Have a parcel collected and sent.", ["to"]),
    ("parcel_track", "See where a parcel is.", ["parcel"]),
    ("task_create", "Put a new task on someone's task list.", ["person", "task"]),
    ("task_close", "Mark a task as finished.", ["task"]),
    ("document_search", "Search the company's documents for a text.", ["query"]),
    ("document_share", "Give someone access to a document.", ["document", "person"]),
    ("translate_text", "Translate a text into another language.", ["text", "language"]),
]
TOOLS = {name: tool(name, what, **{field: TEXT for field in fields}) for name, what, fields in LIST}
FIND = tool("find_tools", "Find the right tool. Say in a few plain words what you need to do. You get the closest tools.", need=TEXT)
BRIEF = "You are an office assistant. Do what the person asks with one tool."

# (what someone in the office says, the tool it needs). Written before the first run.
REQUESTS = [
    ("Maya's train gets in late, can you make our two o'clock with her three o'clock instead?", "calendar_move_event"),
    ("When could Omar, Lucy and I all sit down together this week?", "calendar_find_free_time"),
    ("The screen in the blue room is dead again.", "room_report_fault"),
    ("We don't need the blue room on Friday after all.", "room_release"),
    ("I'm away until the ninth, can anyone who writes to me be told automatically?", "mail_out_of_office"),
    ("Tell everyone in the design channel that lunch is here.", "chat_message_channel"),
    ("Let Pavel know on chat that I am five minutes late.", "chat_message_person"),
    ("Am I allowed to go first class to the Lisbon meeting?", "travel_policy"),
    ("I need a bed for the night in Leeds on Tuesday.", "travel_book_hotel"),
    ("I paid 42 dollars for the taxi myself, I'd like it back.", "expense_submit"),
    ("Did I ever get my money back for that taxi?", "expense_status"),
    ("Has Northlight paid us yet?", "invoice_status"),
    ("Northlight is three weeks late, give them a polite nudge.", "invoice_remind"),
    ("How many holidays do I have left?", "leave_balance"),
    ("I'd like the last week of June off.", "leave_request"),
    ("Ruth has a fever and won't be in.", "leave_report_sick"),
    ("I can't get into the payroll system, I've forgotten what I typed last time.", "it_reset_password"),
    ("My keyboard types everything twice.", "it_open_ticket"),
    ("Any news on ticket 881?", "it_ticket_status"),
    ("Are there any staples left?", "supplies_stock"),
    ("Two people from the bank are coming at ten, the front desk should know.", "visitor_register"),
    ("Where has the box to Oslo got to?", "parcel_track"),
    ("Hugo should be able to open the budget file.", "document_share"),
    ("The thing about the new door sign is finished, you can take it off the list.", "task_close"),
]


def words(text):
    return set(re.findall(r"[a-z]+", text.lower().replace("_", " "))) - {"a", "an", "the", "to", "of", "in", "is", "that", "for", "or", "and", "i"}


def closest(need, how_many=5):
    """The tools whose name and description share the most words with the need. No model is used here."""
    need = words(need)
    order = sorted(LIST, key=lambda each: -len(need & words(each[0] + " " + each[1])))
    return [name for name, _, _ in order[:how_many]]


def first_call(reply):
    calls = reply["message"].get("tool_calls") or []
    return (calls[0]["function"]["name"], calls[0]["function"].get("arguments") or {}) if calls else (None, {})


def choose(ask, way, request, trace):
    """Which tool does the model pick? Returns its name, and the names it could choose from."""
    messages = [{"role": "system", "content": BRIEF}, {"role": "user", "content": request}]

    def call(tools):
        trace.add("model_request", messages=list(messages), tools=[each["function"]["name"] for each in tools])
        reply = ask(messages, tools)
        trace.add("model_reply", reply=reply)
        return reply

    if way == "all on the desk":
        return first_call(call(list(TOOLS.values())))[0], list(TOOLS)

    reply = call([FIND])
    name, args = first_call(reply)
    need = args.get("need") if isinstance(args, dict) else None
    if name != "find_tools" or not isinstance(need, str):
        return None, []
    found = closest(need)
    trace.add("found", need=need, tools=found)
    messages += [reply["message"], {"role": "tool", "tool_name": "find_tools", "content": "You now have: " + ", ".join(found)}]
    return first_call(call([TOOLS[each] for each in found]))[0], found


WAYS = ["all on the desk", "looked up"]


def main():
    parser = argparse.ArgumentParser(description="Forty tools on a small desk.")
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--desk", action="store_true")
    args = parser.parse_args()
    ask = model.local_model(args.model, args.seed, 16384)
    if args.desk:
        for label, tools in (("no tools", None), ("find_tools", [FIND]), ("all forty", list(TOOLS.values()))):
            reply = ask([{"role": "user", "content": "Hello."}], tools)
            print(f"{label:<11} {reply['prompt_eval_count']:>6} tokens read before an answer")
        return
    for way in WAYS:
        right = tokens = 0
        for request, wanted in REQUESTS:
            trace = model.Trace(quiet=True)
            picked, found = choose(ask, way, request, trace)
            right += picked == wanted
            tokens += trace.total("prompt_eval_count")
            if picked != wanted:
                print(f"   {request}  picked {picked}, wanted {wanted}{'' if wanted in found else ' (it was not among the five)'}")
        print(f"{way:<16} right tool {right} of {len(REQUESTS)}, {tokens / len(REQUESTS):,.0f} tokens read per request")


if __name__ == "__main__":
    main()
