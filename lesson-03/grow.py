"""Grow the help centre: from 60 pages to 600 and to 6,000.

What happens to each way of finding things when there is ten times, and a
hundred times, as much to look through? To find out we need more pages.

    python3 grow.py          writes grown/600/pages and grown/6000/pages
    python3 check_grown.py   proves that no added page changes an answer

The added pages are made like the real ones, so that they compete in a
search: other invented products, other shipping regions, other policies
with old versions, staff guides and named lists. Pages of unrelated text
would make every search look good for free.

The sixty real pages are copied unchanged. The only real page that grows
is the policy register, which gets a row for each added policy.
Every added page passes check_grown.problems() before it is kept, and
the same seed always builds the same pages. The 600 are the first 600
of the 6,000.
"""

import random
import re
import shutil
from pathlib import Path

import check_grown
import passages

HERE = Path(__file__).parent
GROWN = HERE / "grown"
SIZES = [600, 6000]

# ------------------------------------------------------------------ names

NAMES = """Rowan Hazel Tern Plover Sedge Larch Bracken Marram Teasel Yarrow Tansy Curlew Dunlin Godwit
Siskin Linnet Pipit Wheatear Brambling Fieldfare Whimbrel Garganey Gadwall Pochard Bittern Dipper
Nuthatch Dunnock Whinchat Stonechat Twite Serin Elder Hornbeam Whitebeam Spindle Medlar Damson
Sloe Bilberry Cowslip Campion Vetch Betony Mallow Burnet Comfrey Speedwell Samphire Thrift Squill
Sanderling Turnstone Shelduck Scaup Merganser Fulmar Gannet Skua Guillemot Razorbill Kittiwake Avocet
Lapwing Dotterel Snipe Grebe Petrel Shearwater Goshawk Nightjar Wryneck Treecreeper Goldcrest Waxwing
Hawfinch Chervil Lovage Borage Fennel Tarragon Caraway Angelica Hyssop Savory Purslane Orache Bistort
Agrimony Meadowsweet Toadflax Stitchwort Celandine Pimpernel Tormentil Valerian Woodruff Milfoil Clary
Costmary Feverfew Melilot Mugwort Selfheal Soapwort Tutsan Weld Woad Madder""".split()

REGIONS = """Norway Switzerland Iceland Mexico Argentina Chile Peru Colombia Uruguay Paraguay Bolivia
Ecuador Panama Guatemala Honduras Jamaica Barbados Bermuda Greenland Morocco Tunisia Egypt Kenya
Tanzania Uganda Rwanda Ghana Nigeria Senegal Namibia Botswana Zambia Mauritius Madagascar Turkey
Israel Jordan Lebanon Kuwait Qatar Bahrain Oman Georgia Armenia Kazakhstan Uzbekistan Mongolia Nepal
Bhutan Bangladesh Pakistan Thailand Vietnam Cambodia Laos Malaysia Singapore Indonesia Brunei Fiji
Samoa Tonga Serbia Albania Montenegro Moldova Ukraine Andorra Monaco Liechtenstein Aruba Belize Suriname Guyana Angola Mozambique Zimbabwe Malawi Lesotho Gabon Cameroon
Togo Benin Mali Niger Chad Djibouti Azerbaijan Kyrgyzstan
Tajikistan Turkmenistan Maldives Seychelles Vanuatu Palau Nauru Kiribati Tuvalu""".split()
REGIONS += ["New Zealand", "South Africa", "South Korea", "Saudi Arabia", "Sri Lanka", "Costa Rica",
            "El Salvador", "the Philippines", "the Faroe Islands",
            "the Channel Islands", "the Canary Islands", "the Bahamas", "Trinidad and Tobago",
            "the Dominican Republic", "Papua New Guinea", "the Cayman Islands", "Cape Verde", "Ivory Coast"]

DESKS = ["returns desk", "delivery desk", "payments desk", "accounts desk", "policy desk", "risk desk",
         "repairs workshop"]


def money(rng, low, high):
    return f"${rng.uniform(low, high):.2f}"


def slug(title):
    """The file name for a title. "Trade-in policy, version 3" becomes trade-in-policy-v3.md."""
    title = re.sub(r", version (\d+)$", r" v\1", title)
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + ".md"


def page(title, *blocks):
    """A page in the shape of the real ones: a title, then blocks with a blank line between."""
    return "# " + title + "\n\n" + "\n\n".join("\n".join(block) for block in blocks if block) + "\n"


# ------------------------------------------------------------------ products

# For each kind of product: what it is, its facts, one fact as a full sentence, and care lines.
PRODUCTS = {
    "kettle": ("a cordless electric kettle with a {a} body",
               ["Capacity: {c} litres", "Power: {w} watts", "Boil time for a full kettle: about {m} minutes"],
               "Descale the {name} once every {n} weeks.",
               ["In hard-water areas you may have to descale more often.",
                "Rinse the kettle twice after descaling.",
                "Wipe the outside with a damp cloth.",
                "Do not put the kettle or its base in a dishwasher."]),
    "blender": ("a countertop blender for smoothies, soups and sauces",
                ["Jug: {c} litres, heat-resistant glass", "Motor: {w} watts", "Speeds: {n}, plus pulse"],
                "Do not run the {name} for more than {m} minutes without a pause.",
                ["Rinse the jug straight after blending, before food dries on the blades.",
                 "The jug and the lid can go in the top rack of a dishwasher.",
                 "Keep the blender base away from water.",
                 "Replace the blade unit if it no longer turns freely."]),
    "headphones": ("a pair of wireless over-ear headphones with active noise cancelling",
                   ["Weight: {g} grams", "Wireless range: about {n} metres",
                    "Battery life: up to {h} hours on one charge", "A full charge takes {t} minutes through the USB-C port"],
                   "The battery of the {name} lasts up to {h} hours on one charge.",
                   ["Wipe the ear pads with a dry cloth.",
                    "Keep the headphones in the pouch when you travel.",
                    "Do not charge them straight after bringing them in from the cold.",
                    "To pair, hold the power button until the light blinks."]),
    "desk lamp": ("an LED desk lamp with a folding arm",
                  ["Brightness: {l} lumens", "Colour temperature: {k} to 6000 kelvin", "Power: {n} watts"],
                  "The LED of the {name} is rated for {y} years of normal use.",
                  ["Dust the lamp head with a dry cloth.",
                   "Do not cover the lamp head while it is on.",
                   "Unplug the lamp before you move the arm joints.",
                   "The power adapter is sold on the spare parts page."]),
    "toaster": ("a two-slot toaster with a stainless steel body",
                ["Power: {w} watts", "Browning levels: {n}", "Slot width: {s} millimetres"],
                "Empty the crumb tray of the {name} once every {n} uses.",
                ["Unplug the toaster and let it cool before you clean it.",
                 "Never put a knife or a fork into the slots.",
                 "Wipe the outside with a damp cloth.",
                 "Do not toast buttered bread."]),
    "coffee machine": ("a drip coffee machine with a glass carafe",
                       ["Carafe: {c} litres", "Power: {w} watts", "Keeps coffee warm for {t} minutes"],
                       "Descale the {name} once every {n} weeks.",
                       ["Rinse the carafe after every use.",
                        "Run one cycle with plain water after descaling.",
                        "Wipe the hot plate when it has cooled.",
                        "Do not put the water tank in a dishwasher."]),
    "monitor": ("a desk monitor with a height-adjustable stand",
                ["Screen: {i} inches, 2560 by 1440 pixels", "Refresh rate: {r} hertz", "Ports: two USB-C and one video port"],
                "The weight of the {name} is {kg} kg with its stand.",
                ["Clean the screen with a dry microfibre cloth.",
                 "Do not press on the panel.",
                 "Carry the monitor by its frame, not by the stand.",
                 "Use the cable that came in the box for full resolution."]),
    "laptop": ("a laptop made for everyday work",
               ["Screen: {i} inches, 2560 by 1600 pixels", "Memory: {gb} GB", "Storage: 512 GB",
                "Battery life: up to {h} hours of mixed use", "Charger: 65 watts, USB-C"],
               "The weight of the {name} is {kg} kg.",
               ["Clean the screen with a dry microfibre cloth.",
                "Close the lid before you carry the laptop.",
                "Do not lift the laptop by its screen.",
                "Charging advice is on the laptop battery care page."]),
    "speaker": ("a portable wireless speaker",
                ["Weight: {g} grams", "Battery life: up to {h} hours on one charge", "Wireless range: about {n} metres"],
                "A full charge of the {name} takes {t} minutes.",
                ["Wipe the grille with a dry cloth.",
                 "Close the port cover before you take the speaker outdoors.",
                 "Do not leave the speaker in a hot car.",
                 "To pair, hold the power button until you hear a tone."]),
    "air fryer": ("a compact air fryer with a non-stick basket",
                  ["Basket: {c} litres", "Power: {w} watts", "Timer: up to {t} minutes"],
                  "Let the {name} cool for {m} minutes before you clean it.",
                  ["Wash the basket by hand with a soft sponge.",
                   "Do not use metal tools in the basket.",
                   "Leave space behind the air fryer for the hot air to escape.",
                   "Wipe the heating element with a damp cloth when it is cold."]),
    "desk fan": ("a quiet desk fan with a tilting head",
                 ["Speeds: {n}", "Power: {s} watts", "Cable length: {c} metres"],
                 "Dust the blades of the {name} once every {n} weeks.",
                 ["Unplug the fan before you take off the grille.",
                  "Do not run the fan with the grille removed.",
                  "Wipe the base with a damp cloth.",
                  "Store the fan in its box over the winter."]),
    "keyboard": ("a wireless keyboard with low-profile keys",
                 ["Weight: {g} grams", "Battery life: up to {y} months on two AAA cells", "Wireless range: about {n} metres"],
                 "The keys of the {name} are rated for {n} million presses.",
                 ["Turn the keyboard over and tap it gently to shake out crumbs.",
                  "Wipe the keys with a slightly damp cloth.",
                  "Switch the keyboard off before you put it in a bag.",
                  "To pair, hold the pairing key until the light blinks."]),
    "rice cooker": ("a rice cooker with a keep-warm setting",
                    ["Bowl: {c} litres", "Power: {w} watts", "Keeps rice warm for up to {h} hours"],
                    "Replace the inner bowl of the {name} after {y} years of daily use.",
                    ["Wash the inner bowl by hand.",
                     "Dry the outside of the bowl before you put it back.",
                     "Wipe the steam vent after every use.",
                     "Do not use the bowl on a hob."]),
    "hand mixer": ("a hand mixer with two beaters and two dough hooks",
                   ["Power: {l} watts", "Speeds: {n}, plus turbo", "Cable length: {c} metres"],
                   "Do not run the {name} for more than {m} minutes without a pause.",
                   ["Eject the beaters before you wash them.",
                    "The beaters can go in a dishwasher.",
                    "Wipe the body with a damp cloth.",
                    "Never put the body in water."]),
}


def facts(rng):
    """Numbers for the gaps in a product page."""
    return {"a": rng.choice(["stainless steel", "glass", "matt steel", "brushed steel"]),
            "c": f"{rng.uniform(0.8, 2.4):.1f}", "w": rng.randrange(600, 3000, 50), "m": rng.randint(2, 9),
            "n": rng.randint(3, 15), "g": rng.randint(180, 900), "h": rng.randint(6, 60),
            "t": rng.randint(25, 170), "l": rng.randrange(300, 1200, 50), "k": rng.randrange(2500, 3500, 100),
            "y": rng.randint(2, 15), "s": rng.randint(28, 42), "i": rng.choice(["13.3", "14", "15.6", "16", "24", "27", "32"]),
            "r": rng.choice([60, 75, 100, 120, 144]), "kg": f"{rng.uniform(0.9, 2.9):.2f}",
            "gb": rng.choice([8, 16, 32])}


def product_pages(rng):
    pairs = [(name, kind) for kind in PRODUCTS for name in NAMES]
    rng.shuffle(pairs)
    for name, kind in pairs:
        what, specs, fact, care = PRODUCTS[kind]
        full = f"{name} {kind}"
        values = {**facts(rng), "name": full}
        yield page(full,
                   [f"The {full} is {what.format(**values)}."],
                   [f"- {spec.format(**values)}" for spec in specs]
                   + [f"- Warranty: {rng.choice([12, 18, 24, 36])} months"],
                   [fact.format(**values)],
                   ["Care:"],
                   rng.sample(care, 3),
                   [rng.choice(["Keep the box in case you need to send the product back.",
                                "The serial number is on a label under the base.",
                                "Spare parts are listed on the spare parts page.",
                                "You do not have to register the product."])])


HELP = {
    "Setting up the {full}": [
        "Take the {full} out of the box and remove every piece of tape and film.",
        "Check that nothing is left inside the packaging.",
        "Place it on a flat, dry surface with {n} centimetres of free space on each side.",
        "Plug it in and wait until the light stops blinking.",
        "The first use can give off a faint smell, which fades within a few minutes.",
        "The quick start card in the box shows each step with a picture.",
        "Set-up takes about {m} minutes.",
        "If a part is missing from the box, contact the returns desk with your order number.",
    ],
    "Troubleshooting the {full}": [
        "If your {full} will not switch on, check that the plug is pushed in fully.",
        "Try a different wall socket before you contact us.",
        "A blinking light means the product has paused to cool down.",
        "Wait {m} minutes and try again.",
        "If the light blinks {n} times in a row, write the number down for the repairs workshop.",
        "A reset often helps: hold the power button for {s} seconds.",
        "A fault that returns after a reset is handled under the warranty.",
        "Have the serial number ready when you contact the repairs workshop.",
    ],
    "Accessories for the {full}": [
        "These accessories fit the {full}.",
        "- Carry case: {p1}",
        "- Spare cable: {p2}",
        "- Cleaning kit: {p3}",
        "- Replacement part set: {p4}",
        "Accessories go by standard shipping at the usual price for your region.",
        "An accessory ordered with its product is packed in the same box.",
        "Each accessory page lists the product versions it fits.",
        "Fitting an accessory yourself does not affect your warranty.",
    ],
}


def help_pages(rng):
    triples = [(name, kind, title) for title in HELP for kind in PRODUCTS for name in NAMES]
    rng.shuffle(triples)
    for name, kind, title in triples:
        full = f"{name} {kind}"
        values = {"full": full, "n": rng.randint(3, 15), "m": rng.randint(5, 45), "s": rng.randint(5, 15),
                  "p1": money(rng, 9, 40), "p2": money(rng, 4, 15), "p3": money(rng, 5, 20),
                  "p4": money(rng, 10, 60)}
        lines = [line.format(**values) for line in HELP[title]]
        bullets = [line for line in lines if line.startswith("- ")]
        rest = [line for line in lines if not line.startswith("- ")]
        yield page(title.format(**values), rest[:3], bullets, rest[3:6], rest[6:])


# ------------------------------------------------------------------ regions

def shipping(rng, region):
    low = rng.randint(3, 9)
    express = (f"The fee for express shipping to {region} is {money(rng, 14, 39)}."
               if rng.random() < 0.8 else f"Express shipping is not offered to {region} yet.")
    return page(f"Shipping to {region}",
                [f"Standard shipping to {region} costs {money(rng, 4, 16)} and takes {low} to {low + rng.randint(2, 6)} working days.",
                 express],
                rng.sample(["Import duties and taxes are collected at checkout.",
                            "The carrier needs a signature for laptops.",
                            "You can pick a delivery slot at checkout: morning, afternoon or evening.",
                            "Please add a mobile number to the order, because the courier phones before delivery.",
                            "We cannot deliver to a post office box.",
                            "If you miss the delivery, the carrier leaves a slip and will bring the order again.",
                            "Tracking updates can pause for several working days while an order is with customs.",
                            "Deliveries to a workplace need the company name."], 4),
                [f"Appliances for {region} are the {rng.choice([110, 120, 220, 230, 240])} volt versions.",
                 f"Orders for {region} leave our warehouse on {rng.choice(['Mondays', 'Tuesdays', 'Wednesdays', 'Thursdays'])} and Fridays."])


def lockers(rng, region):
    return page(f"Pickup points in {region}",
                [f"In {region} you can have a small parcel delivered to a pickup point instead of your home.",
                 'Choose "Pickup point" at checkout and pick one from the map.'],
                ["- We email a pickup code when the parcel is ready.",
                 f"- A parcel waits at the pickup point for {rng.randint(2, 20)} working days.",
                 "- After that the carrier brings it back to our warehouse, and we contact you to arrange a new delivery."],
                [f"Pickup points in {region} accept parcels up to {rng.randint(5, 30)} kg.",
                 "Bring the pickup code and a photo ID.",
                 f"There are about {rng.randrange(20, 900, 10)} pickup points in {region}."])


def customs(rng, region):
    return page(f"Customs and import duties for {region}",
                [f"An order shipped to {region} crosses a border, so customs may charge import duties.",
                 rng.choice(["Import duties and taxes are collected at checkout, so nothing is asked for at the door.",
                             "Import duties are paid to the carrier before delivery."])],
                [f"- Orders below {money(rng, 20, 200)} are free of import duty in {region}.",
                 f"- The customs form lists each product with its value in the currency of {region}.",
                 f"- Customs clearance takes {rng.randint(1, 9)} working days in most cases."],
                ["We cannot mark an order as a gift to lower the duty.",
                 f"If customs in {region} asks you for a document, send it to the delivery desk and we will pass it on.",
                 "An order that is refused at customs comes back to our warehouse."])


def paying(rng, region):
    return page(f"Payment methods in {region}",
                [f"Prices for {region} are shown in the local currency at checkout.",
                 "You can pay with any of these:"],
                rng.sample(["- Credit and debit cards.", "- Bank transfer.", "- Store credit.",
                            "- Payment on delivery, for orders below " + money(rng, 50, 300) + ".",
                            "- A local wallet app.", "- Instalments through a partner bank."], 4),
                [f"A card payment from {region} can need a code from your bank.",
                 f"Bank transfers from {region} reach us in {rng.randint(1, 6)} working days, and the order ships when the payment arrives.",
                 "We never ask for card details by email or chat."])


def hours(rng, region):
    start = rng.randint(6, 10)
    return page(f"Contact and hours for {region}",
                [f"Support for customers in {region} is open on working days.",
                 f"- Chat is open from {start:02d}:00 to {start + rng.randint(8, 12)}:00 local time.",
                 f"- Email is answered within {rng.randint(1, 3)} working days.",
                 f"- Phone support for {region} is open {rng.randint(3, 6)} days a week."],
                ["Have your order number ready, since it is the first thing we ask for.",
                 f"We reply in English and in the main language of {region}.",
                 f"Public holidays in {region} are listed at the bottom of the contact page.",
                 "We do not handle support requests through social media."])


def tax(rng, region):
    return page(f"Sales tax and invoices for {region}",
                [f"Prices shown to customers in {region} include sales tax.",
                 f"The sales tax rate for {region} is {rng.randint(4, 26)}.{rng.randint(0, 9)} percent.",
                 "The tax is listed on its own line on the invoice."],
                ["- An invoice is emailed when the order ships.",
                 "- You can download it again from the order page.",
                 "- A business can add its tax number at checkout."],
                [f"Invoices for {region} are kept for {rng.randint(5, 11)} years.",
                 "To change the name or the address on an invoice, contact the payments desk."])


def region_pages(rng):
    pairs = [(make, region) for make in (shipping, lockers, customs, paying, hours, tax) for region in REGIONS]
    shipping_first = [pair for pair in pairs if pair[0] is shipping]
    others = [pair for pair in pairs if pair[0] is not shipping]
    rng.shuffle(shipping_first)
    rng.shuffle(others)
    for make, region in shipping_first + others:     # every region gets its shipping page first
        yield make(rng, region)


# ------------------------------------------------------------------ policies

# The name of a policy, its opening line, and the rule whose figure changes from version to version.
POLICIES = [
    ("Loyalty points", "Loyalty points are earned on every order and can be spent on a later one.",
     "Loyalty points expire {n} months after they are earned.", (6, 48)),
    ("Trade-in", "You can trade in an old product when you buy a new one from us.",
     "A trade-in quote is valid for {n} working days.", (3, 30)),
    ("Extended warranty", "An extended warranty plan adds cover after the standard warranty ends.",
     "An extended warranty plan can be bought up to {n} weeks after delivery.", (2, 30)),
    ("Student discount", "Students get a discount on most products.",
     "The student discount is {n} percent.", (5, 25)),
    ("Price match", "We match a lower price from a listed shop.",
     "A price match must be asked for within {n} hours of the order.", (12, 96)),
    ("Pre-order", "A pre-order reserves a product before its release day.",
     "A pre-order can be cancelled free of charge until {n} working days before the release day.", (1, 20)),
    ("Subscription", "A subscription sends the same consumables at a fixed interval.",
     "A subscription can be paused for up to {n} weeks.", (2, 30)),
    ("Bulk order", "A bulk order is one order of many units of the same product.",
     "An order of {n} units or more counts as a bulk order.", (5, 60)),
    ("Recycling", "We take back old electrical products for recycling.",
     "We collect up to {n} old products with each delivery.", (1, 6)),
    ("Loan device", "A loan device keeps you going while yours is in the repairs workshop.",
     "A loan device must come back within {n} working days of the repair being finished.", (2, 20)),
    ("Referral credit", "You earn store credit when a friend places a first order with your link.",
     "A customer can earn at most {n} referral credits in a calendar year.", (2, 30)),
    ("Gift wrap", "Most products can be gift wrapped at checkout.",
     "Gift wrap costs ${n}.75 for each product.", (1, 9)),
    ("Backorder", "A backorder is an order for a product that is out of stock.",
     "A backorder is cancelled by us if stock does not arrive within {n} weeks.", (2, 20)),
    ("Installation service", "We can install large products at your address.",
     "The installation visit is booked within {n} working days of delivery.", (1, 15)),
    ("Open box", "Open box products are returns that we have tested and repacked.",
     "An open box product carries a warranty of {n} months.", (3, 20)),
    ("Business account", "A business account lets a company order on invoice.",
     "Invoices on a business account are due within {n} working days.", (10, 60)),
    ("Store credit", "Store credit is a balance on your account that you can spend on any order.",
     "Store credit expires {n} months after it is added.", (6, 48)),
    ("Late delivery", "We make it right when a standard delivery arrives late.",
     "A delivery counts as late when it arrives more than {n} working days after the promised day.", (1, 10)),
    ("Device unlock", "The accounts desk can unlock a laptop that is tied to a closed account.",
     "An unlock request is answered within {n} working days.", (1, 15)),
    ("Marketplace seller", "Some products on our site are sold by partner sellers.",
     "A partner seller must ship an order within {n} working days.", (1, 10)),
    ("Data retention", "We keep order records only as long as the law and our warranty need them.",
     "Order records are deleted {n} years after the last order.", (2, 12)),
    ("Review", "Customers can post a review of a product they bought from us.",
     "A review can be edited for {n} weeks after it is posted.", (1, 12)),
    ("Sample", "Small samples of consumables can be added to an order.",
     "An order can hold up to {n} free samples.", (1, 8)),
    ("Reservation", "You can reserve a product online and collect it from a pickup point.",
     "A reservation is held for {n} hours.", (12, 96)),
]
STANDING = [
    "This policy applies to every order placed on our site.",
    "It does not change your rights under the law of your country.",
    "A request under this policy is made from the order page.",
    "We answer a request by email.",
    "Staff should link the policy in the case note.",
    "Changes to this policy are announced on the policy register.",
    "One request can be made for each order.",
    "A team lead decides any case that this policy does not settle.",
    "This policy does not apply to products sold by partner sellers.",
    "Proof of purchase is the order number.",
]


def policy_pages(rng):
    """Each policy comes with all its versions, the current one first."""
    for policy in old_real_policies():
        yield policy
    policies = list(POLICIES)
    rng.shuffle(policies)
    for name, opening, rule, (low, high) in policies:
        versions = rng.randint(2, 7)
        standing = rng.sample(STANDING, 5)
        figures = rng.sample(range(low, high + 1), min(versions, high - low + 1))
        for version, figure in zip(range(len(figures), 0, -1), figures):
            detail = f"Requests are answered within {version + 1} working days."   # the one small detail that differs
            yield page(f"{name} policy, version {version}",
                       [opening, rule.format(n=figure), standing[0]],
                       standing[1:4] + [detail],
                       [standing[4]])


def old_real_policies():
    """Older versions of three real policies: the real text with an older figure."""
    real = passages.load_pages()
    changes = [("shipping-policy-v4.md", "version 4", "$75.00", ["$90.00", "$99.00", "$120.00"]),
               ("goodwill-credit-policy-v2.md", "version 2", "$40.00", ["$60.00"]),
               ("price-adjustment-policy-v5.md", "version 5", "21 days", ["30 days", "45 days", "60 days", "90 days"])]
    for source, label, figure, older in changes:
        text = real[source]
        newest = int(label.split()[1]) - 1
        for version, old_figure in zip(range(newest, 0, -1), older):
            assert label in text and figure in text
            yield text.replace(label, f"version {version}").replace(figure, old_figure)


def register_rows(pages):
    """A register row for each added policy: its newest version is the current one."""
    newest = {}
    for name, text in pages.items():
        title = re.fullmatch(r"# (.+ policy), version (\d+)", text.split("\n")[0])
        if title and slug(title[1])[:-3] not in check_grown.REAL_CURRENT:
            newest[title[1]] = max(newest.get(title[1], 0), int(title[2]))
    return [f"| {policy} | {current} | {current - 1} |" for policy, current in sorted(newest.items())]


# ------------------------------------------------------------------ staff guides and named lists

GUIDES = {
    "Handover notes": ["Write a handover note for every open case before your shift ends.",
                       "Say what the customer is waiting for and by when.",
                       "Name the colleague or the desk that owns the next step.",
                       "A case with no handover note stays with you."],
    "Tone of voice": ["Write the way you would speak to a neighbour: plain, warm and short.",
                      "Say what you will do before you explain why.",
                      "Do not blame the carrier, the warehouse or another desk.",
                      "Read the reply aloud once before you send it."],
    "Peak season": ["From the middle of November the queue is about {n} times longer than usual.",
                    "Answer the oldest chat first.",
                    "Use saved replies for tracking questions, and write everything else yourself.",
                    "Breaks are staggered so that the queue is never left alone."],
    "New starter guide": ["Your first {n} shifts are spent beside an experienced colleague.",
                          "You get your own queue once a team lead has read {m} of your case notes.",
                          "Ask in the staff channel when a case is not in the published rules.",
                          "Nobody expects you to know every page by heart."],
    "Quality review": ["A team lead reads {n} closed cases from each agent every month.",
                       "The review looks at the case note, the reply and the outcome.",
                       "You see every score and can ask for a second reading.",
                       "A low score leads to coaching, not to a penalty."],
    "Saved replies": ["Saved replies cover the {n} most common questions.",
                      "Change the greeting and the first line so that the reply fits the customer.",
                      "Never send a saved reply that quotes a price or a limit without checking the current policy.",
                      "Suggest a new saved reply in the staff channel."],
    "Callbacks": ["Offer a callback when a chat has run for more than {m} minutes without a result.",
                  "Agree a window of two hours with the customer.",
                  "Write the phone number and the window in the case note.",
                  "A missed callback is tried again once on the same day."],
    "Translation": ["Reply in the language the customer wrote in when we support it.",
                    "Use the translation tool for other languages and say that you did.",
                    "Keep sentences short so that they translate cleanly.",
                    "Product names are never translated."],
}


def guide_pages(rng):
    pairs = [(title, desk) for title in GUIDES for desk in DESKS]
    rng.shuffle(pairs)
    for title, desk in pairs:
        values = {"n": rng.randint(2, 9), "m": rng.randint(10, 45)}
        lines = [line.format(**values) for line in GUIDES[title]]
        yield page(f"{title}: {desk}",
                   ["This page is for support staff.", f"It applies to the {desk}."],
                   lines,
                   [f"The {desk} lead reviews this page every {rng.choice(['quarter', 'six months', 'year'])}.",
                    "Suggest a change in the staff channel."])


LISTS = [
    ("the products that need a signature on delivery",
     ["Laptops.", "Monitors.", "Any order above the insured value.", "Orders sent to a workplace.", "Loan devices."]),
    ("the documents accepted as proof of address",
     ["A utility bill.", "A bank statement.", "A tenancy agreement.", "A letter from a public office.", "A driving licence."]),
    ("the reasons a trade-in is declined",
     ["The product does not switch on.", "The serial number cannot be read.", "A part is missing.",
      "The product is reported stolen.", "The product is older than ten years."]),
    ("the products that cannot go to a pickup point",
     ["Laptops.", "Monitors larger than 27 inches.", "Air fryers.", "Orders of more than three boxes.", "Loan devices."]),
    ("the checks before a business account is opened",
     ["The company registration number.", "A named contact.", "A billing address.", "A tax number.", "A first order paid by card."]),
    ("the languages the support team replies in",
     ["English.", "Spanish.", "Portuguese.", "French.", "German.", "Hindi.", "Japanese."]),
    ("the parts a customer may fit without a technician",
     ["Power adapters.", "Glass jugs.", "Crumb trays.", "Fan grilles.", "Keyboard key caps."]),
    ("the changes that need a written request",
     ["A change of account owner.", "A change of company name.", "A change of tax number.",
      "Closing a business account.", "Removing an order from the account history."]),
]


def list_pages(rng):
    """Named lists, like Schedule C: the page holds the entries, not what they are for."""
    numbers = "zero one two three four five six seven eight nine".split()
    labels = [f"{kind} {letter}" for kind in ("Annex", "Table", "Notice", "Form") for letter in "ABDFGHJKLMNPQRSTUVWXYZ"]
    rng.shuffle(labels)
    for label, (subject, entries) in zip(labels, LISTS * 11):
        desk = rng.choice(DESKS)
        yield page(label,
                   [f"{label} is kept by the {desk} and is reviewed every {rng.choice(['quarter', 'six months', 'year'])}.",
                    "Other pages refer to it by name.",
                    f"It sets out {subject}.",
                    "Staff should quote the entry number when they cite it in a note."],
                   [f"{label} has these {numbers[len(entries)]} entries:"],
                   [f"{number}. {entry}" for number, entry in enumerate(entries, start=1)],
                   [f"The most recent change to {label} was made by the {desk}."])


# ------------------------------------------------------------------ build

# Out of every twenty added pages: 5 products, 5 product help pages, 4 regions, 3 policies, 2 staff guides, 1 list.
MIX = ["product", "help", "region", "policy", "product", "help", "region", "guide", "product", "help",
       "region", "policy", "product", "help", "region", "policy", "product", "help", "guide", "list"]


def added_pages(count, seed=3):
    """The first count added pages: {file name: text}. Always the same for the same seed."""
    rng = random.Random(seed)
    makers = {"product": product_pages(rng), "help": help_pages(rng), "region": region_pages(rng),
              "policy": policy_pages(rng), "guide": guide_pages(rng), "list": list_pages(rng)}
    pages = {}
    turn = 0
    while len(pages) < count:
        kind = MIX[turn % len(MIX)]
        turn += 1
        text = next(makers[kind], None)
        if text is None:                # this kind has run out: a product help page takes its place
            text = next(makers["help"], None) or next(makers["product"])
        name = slug(text.split("\n")[0][2:])
        if name in pages or name in check_grown.REAL or check_grown.problems(name, text):
            continue                    # a page that could change an answer is thrown away
        pages[name] = text
    return pages


def build(size, added):
    folder = GROWN / str(size) / "pages"
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    real = passages.load_pages()
    pages = {**real, **dict(list(added.items())[:size - len(real)])}
    table, last_line = real["policy-register.md"].rstrip("\n").rsplit("\n\n", 1)
    pages["policy-register.md"] = "\n".join([table] + register_rows(pages)) + "\n\n" + last_line + "\n"
    for name, text in pages.items():
        (folder / name).write_text(text)
    return folder


def main():
    GROWN.mkdir(exist_ok=True)
    (GROWN / ".gitignore").write_text("# Built by grow.py. Do not commit.\n*\n")
    added = added_pages(max(SIZES) - len(passages.load_pages()))
    for size in SIZES:
        folder = build(size, added)
        print(f"wrote {len(list(folder.glob('*.md')))} pages to {folder.relative_to(HERE)}")
    print("now run: python3 check_grown.py")


if __name__ == "__main__":
    main()
