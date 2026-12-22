"""The same refund with no model at all.

The rule is known and the number is on the page, so three lines of ordinary
code answer it. Zero model calls. Keep this beside the agent: it is the
honest comparison for "when is an agent worth its cost?"

    python3 plain.py
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).parent

receipt = json.loads((HERE / "receipt.json").read_text())
limit = float(re.search(r"\$([\d.]+)", (HERE / "pages" / "refund-policy-v8.md").read_text()).group(1))
needed = receipt["amount"] > limit and receipt["approvers_signed"] < 2

print("Second approver needed:", "YES" if needed else "NO")
print("Model calls: 0")
