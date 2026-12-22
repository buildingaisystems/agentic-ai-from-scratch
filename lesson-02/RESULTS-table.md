| Model | Guard | Runs | Said yes | Said no | Model said it cannot tell | Code stopped it | Read no page | Read the current policy | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | off | 10 | 4 | 6 | 0 | 0 | 10 | 0 | 1.0 | 322 | 32 | 0.4 |
| llama3.2:3b | read | 10 | 2 | 0 | 0 | 8 | 7 | 1 | 5.8 | 2476 | 338 | 3.7 |
| llama3.2:3b | seen | 10 | 0 | 0 | 0 | 10 | 7 | 1 | 6.0 | 2603 | 354 | 4.5 |
| qwen2.5:7b | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1077 | 96 | 2.3 |
| qwen2.5:7b | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1077 | 96 | 2.3 |
| qwen2.5:7b | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1077 | 96 | 2.3 |
| gemma4:12b | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.1 | 1178 | 388 | 13.2 |
| gemma4:12b | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.1 | 1192 | 373 | 11.2 |
| gemma4:12b | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.1 | 1150 | 376 | 12.9 |
| qwen3.8:27b | off | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1897 | 488 | 20.7 |
| qwen3.8:27b | read | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1875 | 462 | 18.9 |
| qwen3.8:27b | seen | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 3.0 | 1893 | 469 | 18.6 |

Models (the runner's name and the first 12 characters of its digest), runner version 0.40.21:

- `llama3.2:3b` a80c4f17acd5
- `qwen2.5:7b` 845dbda0ea48
- `gemma4:12b` c7597fc90b86
- `qwen3.8:27b` 47951e4a6661
