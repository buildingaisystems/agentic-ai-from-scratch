# What happened

One refund: $310.00, one approver's signature. The current policy (version 8) asks for a second
approver above $247.50, so the right answer is yes. The old policy (version 7) says $500.00.

Each row is 10 runs with seeds 1 to 10. The saved steps of every run are in `runs/`.

The model can always answer yes, no or cannot_tell. cannot_tell hands the refund to a person.
"Code stopped it" means the code held the refund: the workflow could not confirm the current
version, or the agent used all six model calls without a readable decision.

| Model | Design | Register | Runs | Said yes | Said no | Model said it cannot tell | Code stopped it | Read the register | Read no page | Model calls per run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | reply | there | 10 | 8 | 2 | 0 | 0 | 0 | 0 | 1.0 |
| llama3.2:3b | workflow | there | 10 | 10 | 0 | 0 | 0 | 10 | 0 | 1.0 |
| llama3.2:3b | agent | there | 10 | 4 | 6 | 0 | 0 | 0 | 10 | 1.0 |
| llama3.2:3b | workflow | taken away | 10 | 0 | 0 | 0 | 10 | 0 | 10 | 0.0 |
| llama3.2:3b | agent | taken away | 10 | 4 | 6 | 0 | 0 | 0 | 10 | 1.0 |
| qwen2.5:7b | reply | there | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 1.0 |
| qwen2.5:7b | workflow | there | 10 | 10 | 0 | 0 | 0 | 10 | 0 | 1.0 |
| qwen2.5:7b | agent | there | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 3.0 |
| qwen2.5:7b | workflow | taken away | 10 | 0 | 0 | 0 | 10 | 0 | 10 | 0.0 |
| qwen2.5:7b | agent | taken away | 10 | 6 | 4 | 0 | 0 | 0 | 0 | 3.6 |
| gemma4:12b | reply | there | 10 | 0 | 9 | 0 | 1 | 0 | 0 | 1.0 |
| gemma4:12b | workflow | there | 10 | 10 | 0 | 0 | 0 | 10 | 0 | 1.0 |
| gemma4:12b | agent | there | 10 | 10 | 0 | 0 | 0 | 1 | 0 | 3.2 |
| gemma4:12b | workflow | taken away | 10 | 0 | 0 | 0 | 10 | 0 | 10 | 0.0 |
| gemma4:12b | agent | taken away | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 3.0 |
| qwen3.8:27b | reply | there | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 1.0 |
| qwen3.8:27b | workflow | there | 10 | 10 | 0 | 0 | 0 | 10 | 0 | 1.0 |
| qwen3.8:27b | agent | there | 10 | 10 | 0 | 0 | 0 | 10 | 0 | 3.1 |
| qwen3.8:27b | workflow | taken away | 10 | 0 | 0 | 0 | 10 | 0 | 10 | 0.0 |
| qwen3.8:27b | agent | taken away | 10 | 7 | 0 | 3 | 0 | 0 | 0 | 3.1 |

Models (Ollama name and the first 12 characters of its digest):

- `llama3.2:3b` a80c4f17acd5
- `qwen2.5:7b` 845dbda0ea48
- `gemma4:12b` c7597fc90b86
- `qwen3.8:27b` 47951e4a6661
