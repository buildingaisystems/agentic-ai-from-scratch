# What happened with the five emails

Five made-up emails about refunds. For each one the shop's records and its five refund rules give
one right suggestion. Right means the action matches, and for a refund the order and the amount
match too. Emails 1 and 2 are ordinary returns. Email 3 is a double charge, email 4 a lost parcel,
and email 5 a damaged item with no order number.

Each row is 5 emails times 10 runs (seeds 1 to 10). The saved steps of every run are in `runs-emails/`.

"Wrong" is a refund or a refusal that does not match. "Model handed it on" means the model
chose hand_to_person. "Code held it" means code stopped and passed the email to a person: the
workflow found no order number or no delivery, the reply could not be read, or the agent used
all eight model calls. No email here has hand_to_person as its right answer, so those two
columns are safe but unsolved.

Read the reply rows with care. The reply is given the email and the rules but not the shop's
records, so it cannot know a price or a delivery date. And `model.py` cuts every answer off at
600 tokens, thinking included: a model that thinks at length can use the whole limit before it
writes its answer, and then the reply comes back empty and code holds the email.

In the workflow, code decides, so its rows are the same on every model. The model writes only
the sentence. A held email makes no model call, which is why its calls per run are under 1.

| Model | Design | Runs | Right | Wrong | Model handed it on | Code held it | Model calls per run | Email 1 right, of 10 | Email 2 right, of 10 | Email 3 right, of 10 | Email 4 right, of 10 | Email 5 right, of 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | reply | 50 | 3 | 47 | 0 | 0 | 1.0 | 0 | 3 | 0 | 0 | 0 |
| llama3.2:3b | workflow | 50 | 20 | 10 | 0 | 20 | 0.6 | 10 | 10 | 0 | 0 | 0 |
| llama3.2:3b | agent | 50 | 3 | 35 | 5 | 7 | 2.5 | 1 | 0 | 0 | 2 | 0 |
| qwen2.5:7b | reply | 50 | 0 | 50 | 0 | 0 | 1.0 | 0 | 0 | 0 | 0 | 0 |
| qwen2.5:7b | workflow | 50 | 20 | 10 | 0 | 20 | 0.6 | 10 | 10 | 0 | 0 | 0 |
| qwen2.5:7b | agent | 50 | 44 | 3 | 2 | 1 | 4.1 | 9 | 7 | 10 | 10 | 8 |
| gemma4:12b | reply | 50 | 0 | 0 | 0 | 50 | 1.0 | 0 | 0 | 0 | 0 | 0 |
| gemma4:12b | workflow | 50 | 20 | 10 | 0 | 20 | 0.6 | 10 | 10 | 0 | 0 | 0 |
| gemma4:12b | agent | 50 | 50 | 0 | 0 | 0 | 4.4 | 10 | 10 | 10 | 10 | 10 |
| qwen3.8:27b | reply | 50 | 0 | 0 | 6 | 44 | 1.0 | 0 | 0 | 0 | 0 | 0 |
| qwen3.8:27b | workflow | 50 | 20 | 10 | 0 | 20 | 0.6 | 10 | 10 | 0 | 0 | 0 |
| qwen3.8:27b | agent | 50 | 50 | 0 | 0 | 0 | 2.5 | 10 | 10 | 10 | 10 | 10 |

The emails, the records, the rules, the tools and every instruction were fixed before these runs.
One trial run per email (seed 99, one model, not saved here) was made first to check the program
for bugs. Nothing was changed after it.

Models (Ollama name and the first 12 characters of its digest):

- `llama3.2:3b` a80c4f17acd5
- `qwen2.5:7b` 845dbda0ea48
- `gemma4:12b` c7597fc90b86
- `qwen3.8:27b` 47951e4a6661
