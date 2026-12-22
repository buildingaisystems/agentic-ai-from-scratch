# Lesson 3: what the runs showed

Written by run_all.py from the runs saved under runs/. Nothing here is typed by hand.

Right: the answer holds every string the question must include. For a question with no answer: the reply said found is false. A run with no usable answer is never right. The last column counts runs where the answer held the right figure while found was false. They are counted as right, because the rule only looks at the answer text.

For the four old-page questions the string is the current figure, not yes or no. "Old page: right yes or no" in the second table counts the runs whose answer also started with the right word.

The citation columns count what citation.py said about the source and the line of each run. "Said not found" has no citation to check. Seconds are rough: they include the server loading a model.

The last rows of a table are `claude-opus-5-5`: one rented model, run once, for reference. It is not run by run_all.py. What is different about its runs is under "How it was run".

## Part A, sitting 3: search then write, against search as a tool (60 pages)

Right answers, by kind of question:

| Model | Design | Runs | Right | Exact words | Other words | List | Old page | No answer | Counted right, but said not found |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Search by meaning, then write | 60 | 37 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 2 of 12 | 11 of 12 | 4 |
| llama3.2:3b | Agent with search by meaning as a tool | 60 | 4 of 60 | 1 of 12 | 3 of 12 | 0 of 12 | 0 of 12 | 0 of 12 | 2 |
| qwen2.5:7b | Search by meaning, then write | 60 | 34 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 1 of 12 | 9 of 12 | 0 |
| qwen2.5:7b | Agent with search by meaning as a tool | 60 | 31 of 60 | 11 of 12 | 5 of 12 | 0 of 12 | 7 of 12 | 8 of 12 | 3 |
| gemma4:12b | Search by meaning, then write | 60 | 48 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| gemma4:12b | Agent with search by meaning as a tool | 60 | 52 of 60 | 12 of 12 | 11 of 12 | 10 of 12 | 12 of 12 | 7 of 12 | 0 |
| qwen3.8:27b | Search by meaning, then write | 60 | 46 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 10 of 12 | 12 of 12 | 0 |
| qwen3.8:27b | Agent with search by meaning as a tool | 60 | 56 of 60 | 12 of 12 | 11 of 12 | 12 of 12 | 12 of 12 | 9 of 12 | 0 |
| claude-opus-5-5 | Search by meaning, then write | 60 | 48 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 12 |
| claude-opus-5-5 | Agent with search by meaning as a tool | 60 | 60 of 60 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 0 |

Citations, counted over the same runs:

| Model | Design | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page (questions with an answer) | Old page: right yes or no |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Search by meaning, then write | 31 | 3 | 1 | 1 | 24 | 0 | 19 of 48 | 5 of 12 |
| llama3.2:3b | Agent with search by meaning as a tool | 3 | 1 | 0 | 0 | 5 | 51 | 2 of 48 | 0 of 12 |
| qwen2.5:7b | Search by meaning, then write | 38 | 3 | 0 | 1 | 18 | 0 | 26 of 48 | 0 of 12 |
| qwen2.5:7b | Agent with search by meaning as a tool | 33 | 2 | 0 | 0 | 18 | 7 | 21 of 48 | 7 of 12 |
| gemma4:12b | Search by meaning, then write | 48 | 0 | 0 | 0 | 12 | 0 | 36 of 48 | 9 of 12 |
| gemma4:12b | Agent with search by meaning as a tool | 48 | 0 | 0 | 0 | 7 | 5 | 45 of 48 | 12 of 12 |
| qwen3.8:27b | Search by meaning, then write | 44 | 0 | 1 | 0 | 14 | 1 | 34 of 48 | 8 of 12 |
| qwen3.8:27b | Agent with search by meaning as a tool | 47 | 0 | 0 | 0 | 9 | 4 | 47 of 48 | 12 of 12 |
| claude-opus-5-5 | Search by meaning, then write | 27 | 0 | 0 | 0 | 33 | 0 | 24 of 48 | 0 of 12 |
| claude-opus-5-5 | Agent with search by meaning as a tool | 48 | 0 | 0 | 0 | 12 | 0 | 48 of 48 | 12 of 12 |

What a run cost, and the checks on the server:

| Model | Design | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) | Runs with a prompt cut | Runs with a reply cut | Runs with a server error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Search by meaning, then write | 1.0 | 514 | 52 | 0.9 | 0 | 0 | 0 |
| llama3.2:3b | Agent with search by meaning as a tool | 5.7 | 4,179 | 152 | 4.7 | 0 | 0 | 0 |
| qwen2.5:7b | Search by meaning, then write | 1.0 | 512 | 51 | 1.9 | 0 | 0 | 0 |
| qwen2.5:7b | Agent with search by meaning as a tool | 3.8 | 2,978 | 149 | 6.7 | 0 | 0 | 0 |
| gemma4:12b | Search by meaning, then write | 1.0 | 546 | 56 | 1.6 | 0 | 0 | 0 |
| gemma4:12b | Agent with search by meaning as a tool | 3.6 | 2,795 | 289 | 6.4 | 1 | 7 | 1 |
| qwen3.8:27b | Search by meaning, then write | 1.0 | 536 | 79 | 4.1 | 0 | 1 | 0 |
| qwen3.8:27b | Agent with search by meaning as a tool | 3.2 | 3,463 | 191 | 12.6 | 0 | 0 | 0 |
| claude-opus-5-5 | Search by meaning, then write | 1.0 | 964 | 158 | 1.8 | 0 | 0 | 0 |
| claude-opus-5-5 | Agent with search by meaning as a tool | 2.8 | 4,417 | 380 | 4.3 | 0 | 0 | 0 |

The same runs, split by kind of question (12 runs in each row):

| Model | Design | Kind of question | Right | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 505 | 56 | 0.9 |
| llama3.2:3b | Search by meaning, then write | other words | 12 of 12 | 6 | 3 | 0 | 0 | 3 | 0 | 6 | 1.0 | 525 | 64 | 0.9 |
| llama3.2:3b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 508 | 56 | 0.9 |
| llama3.2:3b | Search by meaning, then write | old page | 2 of 12 | 1 | 0 | 1 | 0 | 10 | 0 | 1 | 1.0 | 536 | 44 | 0.9 |
| llama3.2:3b | Search by meaning, then write | no answer | 11 of 12 | 0 | 0 | 0 | 1 | 11 | 0 |  | 1.0 | 498 | 39 | 0.7 |
| llama3.2:3b | Agent with search by meaning as a tool | exact words | 1 of 12 | 1 | 0 | 0 | 0 | 0 | 11 | 1 | 5.8 | 4,144 | 131 | 4.3 |
| llama3.2:3b | Agent with search by meaning as a tool | other words | 3 of 12 | 1 | 0 | 0 | 0 | 4 | 7 | 1 | 5.1 | 3,580 | 151 | 5.7 |
| llama3.2:3b | Agent with search by meaning as a tool | list | 0 of 12 | 1 | 1 | 0 | 0 | 0 | 10 | 0 | 5.9 | 4,386 | 162 | 5.5 |
| llama3.2:3b | Agent with search by meaning as a tool | old page | 0 of 12 | 0 | 0 | 0 | 0 | 1 | 11 | 0 | 5.9 | 4,619 | 173 | 4.4 |
| llama3.2:3b | Agent with search by meaning as a tool | no answer | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 |  | 6.0 | 4,168 | 141 | 2.9 |
| qwen2.5:7b | Search by meaning, then write | exact words | 12 of 12 | 11 | 0 | 0 | 1 | 0 | 0 | 11 | 1.0 | 513 | 61 | 1.9 |
| qwen2.5:7b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 516 | 69 | 2.2 |
| qwen2.5:7b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 497 | 58 | 2.0 |
| qwen2.5:7b | Search by meaning, then write | old page | 1 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 536 | 31 | 1.5 |
| qwen2.5:7b | Search by meaning, then write | no answer | 9 of 12 | 0 | 3 | 0 | 0 | 9 | 0 |  | 1.0 | 499 | 34 | 1.3 |
| qwen2.5:7b | Agent with search by meaning as a tool | exact words | 11 of 12 | 10 | 1 | 0 | 0 | 0 | 1 | 11 | 3.0 | 2,182 | 119 | 6.3 |
| qwen2.5:7b | Agent with search by meaning as a tool | other words | 5 of 12 | 7 | 0 | 0 | 0 | 4 | 1 | 5 | 3.8 | 2,856 | 152 | 7.7 |
| qwen2.5:7b | Agent with search by meaning as a tool | list | 0 of 12 | 10 | 1 | 0 | 0 | 0 | 1 | 0 | 3.8 | 2,847 | 143 | 5.5 |
| qwen2.5:7b | Agent with search by meaning as a tool | old page | 7 of 12 | 5 | 0 | 0 | 0 | 6 | 1 | 5 | 4.5 | 3,716 | 170 | 6.8 |
| qwen2.5:7b | Agent with search by meaning as a tool | no answer | 8 of 12 | 1 | 0 | 0 | 0 | 8 | 3 |  | 4.2 | 3,287 | 160 | 4.9 |
| gemma4:12b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 544 | 63 | 1.7 |
| gemma4:12b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 550 | 66 | 2.0 |
| gemma4:12b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 530 | 52 | 1.2 |
| gemma4:12b | Search by meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 575 | 73 | 1.6 |
| gemma4:12b | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 533 | 24 | 1.1 |
| gemma4:12b | Agent with search by meaning as a tool | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 2.7 | 1,773 | 108 | 3.3 |
| gemma4:12b | Agent with search by meaning as a tool | other words | 11 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 11 | 3.2 | 2,529 | 131 | 4.9 |
| gemma4:12b | Agent with search by meaning as a tool | list | 10 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 10 | 4.1 | 3,244 | 298 | 8.1 |
| gemma4:12b | Agent with search by meaning as a tool | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.0 | 2,044 | 131 | 6.8 |
| gemma4:12b | Agent with search by meaning as a tool | no answer | 7 of 12 | 0 | 0 | 0 | 0 | 7 | 5 |  | 4.9 | 4,387 | 779 | 25.9 |
| qwen3.8:27b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 533 | 69 | 6.4 |
| qwen3.8:27b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 542 | 77 | 4.6 |
| qwen3.8:27b | Search by meaning, then write | list | 0 of 12 | 10 | 0 | 0 | 0 | 2 | 0 | 0 | 1.0 | 522 | 54 | 2.0 |
| qwen3.8:27b | Search by meaning, then write | old page | 10 of 12 | 10 | 0 | 1 | 0 | 0 | 1 | 10 | 1.0 | 562 | 170 | 3.5 |
| qwen3.8:27b | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 520 | 24 | 1.4 |
| qwen3.8:27b | Agent with search by meaning as a tool | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 2.0 | 1,654 | 126 | 5.5 |
| qwen3.8:27b | Agent with search by meaning as a tool | other words | 11 of 12 | 11 | 0 | 0 | 0 | 0 | 1 | 11 | 2.8 | 2,967 | 165 | 10.2 |
| qwen3.8:27b | Agent with search by meaning as a tool | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.5 | 3,842 | 249 | 13.8 |
| qwen3.8:27b | Agent with search by meaning as a tool | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.0 | 3,047 | 198 | 12.6 |
| qwen3.8:27b | Agent with search by meaning as a tool | no answer | 9 of 12 | 0 | 0 | 0 | 0 | 9 | 3 |  | 4.5 | 5,808 | 216 | 19.5 |
| claude-opus-5-5 | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 954 | 88 | 1.6 |
| claude-opus-5-5 | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 968 | 108 | 1.6 |
| claude-opus-5-5 | Search by meaning, then write | list | 0 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 0 | 1.0 | 947 | 236 | 3.0 |
| claude-opus-5-5 | Search by meaning, then write | old page | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 990 | 271 | 3.1 |
| claude-opus-5-5 | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 958 | 87 | 1.4 |
| claude-opus-5-5 | Agent with search by meaning as a tool | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 2.4 | 3,181 | 288 | 3.2 |
| claude-opus-5-5 | Agent with search by meaning as a tool | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 2.8 | 4,379 | 398 | 4.6 |
| claude-opus-5-5 | Agent with search by meaning as a tool | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.2 | 5,309 | 474 | 5.2 |
| claude-opus-5-5 | Agent with search by meaning as a tool | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 2.1 | 2,893 | 314 | 3.1 |
| claude-opus-5-5 | Agent with search by meaning as a tool | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 3.6 | 6,323 | 425 | 5.1 |

## Part B, sitting 4: three ways to find things (60 pages)

Prepared search has two rows, one for each search. On 60 pages the rows for search by meaning are the Part A runs, shown again.

Right answers, by kind of question:

| Model | Design | Runs | Right | Exact words | Other words | List | Old page | No answer | Counted right, but said not found |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Paste everything | 60 | 37 of 60 | 11 of 12 | 9 of 12 | 0 of 12 | 7 of 12 | 10 of 12 | 2 |
| llama3.2:3b | Search by meaning, then write | 60 | 37 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 2 of 12 | 11 of 12 | 4 |
| llama3.2:3b | Search by words and meaning, then write | 60 | 29 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 4 of 12 | 10 of 12 | 1 |
| llama3.2:3b | Agent that looks around | 60 | 0 of 60 | 0 of 12 | 0 of 12 | 0 of 12 | 0 of 12 | 0 of 12 | 0 |
| qwen2.5:7b | Paste everything | 60 | 26 of 60 | 12 of 12 | 6 of 12 | 0 of 12 | 4 of 12 | 4 of 12 | 0 |
| qwen2.5:7b | Search by meaning, then write | 60 | 34 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 1 of 12 | 9 of 12 | 0 |
| qwen2.5:7b | Search by words and meaning, then write | 60 | 24 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 0 of 12 | 9 of 12 | 0 |
| qwen2.5:7b | Agent that looks around | 60 | 9 of 60 | 3 of 12 | 0 of 12 | 0 of 12 | 0 of 12 | 6 of 12 | 0 |
| gemma4:12b | Paste everything | 60 | 41 of 60 | 12 of 12 | 12 of 12 | 3 of 12 | 12 of 12 | 2 of 12 | 0 |
| gemma4:12b | Search by meaning, then write | 60 | 48 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| gemma4:12b | Search by words and meaning, then write | 60 | 38 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 11 of 12 | 12 of 12 | 1 |
| gemma4:12b | Agent that looks around | 60 | 49 of 60 | 12 of 12 | 11 of 12 | 12 of 12 | 12 of 12 | 2 of 12 | 0 |
| qwen3.8:27b | Paste everything | 60 | 57 of 60 | 12 of 12 | 12 of 12 | 10 of 12 | 12 of 12 | 11 of 12 | 0 |
| qwen3.8:27b | Search by meaning, then write | 60 | 46 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 10 of 12 | 12 of 12 | 0 |
| qwen3.8:27b | Search by words and meaning, then write | 60 | 39 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| qwen3.8:27b | Agent that looks around | 60 | 57 of 60 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 9 of 12 | 0 |
| claude-opus-5-5 | Paste everything | 60 | 60 of 60 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 0 |
| claude-opus-5-5 | Search by meaning, then write | 60 | 48 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 12 |
| claude-opus-5-5 | Search by words and meaning, then write | 60 | 39 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 12 |
| claude-opus-5-5 | Agent that looks around | 60 | 60 of 60 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 0 |

Citations, counted over the same runs:

| Model | Design | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page (questions with an answer) | Old page: right yes or no |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Paste everything | 27 | 12 | 2 | 5 | 14 | 0 | 23 of 48 | 8 of 12 |
| llama3.2:3b | Search by meaning, then write | 31 | 3 | 1 | 1 | 24 | 0 | 19 of 48 | 5 of 12 |
| llama3.2:3b | Search by words and meaning, then write | 33 | 1 | 0 | 0 | 26 | 0 | 18 of 48 | 6 of 12 |
| llama3.2:3b | Agent that looks around | 0 | 0 | 0 | 0 | 0 | 60 | 0 of 48 | 0 of 12 |
| qwen2.5:7b | Paste everything | 28 | 13 | 0 | 3 | 16 | 0 | 27 of 48 | 6 of 12 |
| qwen2.5:7b | Search by meaning, then write | 38 | 3 | 0 | 1 | 18 | 0 | 26 of 48 | 0 of 12 |
| qwen2.5:7b | Search by words and meaning, then write | 31 | 3 | 0 | 1 | 25 | 0 | 17 of 48 | 0 of 12 |
| qwen2.5:7b | Agent that looks around | 9 | 1 | 0 | 0 | 21 | 29 | 4 of 48 | 1 of 12 |
| gemma4:12b | Paste everything | 55 | 3 | 0 | 0 | 2 | 0 | 40 of 48 | 7 of 12 |
| gemma4:12b | Search by meaning, then write | 48 | 0 | 0 | 0 | 12 | 0 | 36 of 48 | 9 of 12 |
| gemma4:12b | Search by words and meaning, then write | 37 | 0 | 0 | 0 | 22 | 1 | 25 of 48 | 10 of 12 |
| gemma4:12b | Agent that looks around | 43 | 4 | 0 | 0 | 2 | 11 | 43 of 48 | 12 of 12 |
| qwen3.8:27b | Paste everything | 49 | 0 | 0 | 0 | 11 | 0 | 42 of 48 | 12 of 12 |
| qwen3.8:27b | Search by meaning, then write | 44 | 0 | 1 | 0 | 14 | 1 | 34 of 48 | 8 of 12 |
| qwen3.8:27b | Search by words and meaning, then write | 39 | 0 | 0 | 0 | 21 | 0 | 27 of 48 | 11 of 12 |
| qwen3.8:27b | Agent that looks around | 48 | 0 | 0 | 0 | 9 | 3 | 46 of 48 | 12 of 12 |
| claude-opus-5-5 | Paste everything | 48 | 0 | 0 | 0 | 12 | 0 | 48 of 48 | 12 of 12 |
| claude-opus-5-5 | Search by meaning, then write | 27 | 0 | 0 | 0 | 33 | 0 | 24 of 48 | 0 of 12 |
| claude-opus-5-5 | Search by words and meaning, then write | 17 | 0 | 0 | 0 | 43 | 0 | 15 of 48 | 0 of 12 |
| claude-opus-5-5 | Agent that looks around | 48 | 0 | 0 | 0 | 12 | 0 | 48 of 48 | 12 of 12 |

What a run cost, and the checks on the server:

| Model | Design | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) | Runs with a prompt cut | Runs with a reply cut | Runs with a server error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Paste everything | 1.0 | 8,557 | 74 | 1.5 | 0 | 0 | 0 |
| llama3.2:3b | Search by meaning, then write | 1.0 | 514 | 52 | 0.9 | 0 | 0 | 0 |
| llama3.2:3b | Search by words and meaning, then write | 1.0 | 527 | 52 | 1.0 | 0 | 0 | 0 |
| llama3.2:3b | Agent that looks around | 8.0 | 4,707 | 184 | 4.5 | 0 | 0 | 0 |
| qwen2.5:7b | Paste everything | 1.0 | 8,711 | 47 | 2.1 | 0 | 0 | 0 |
| qwen2.5:7b | Search by meaning, then write | 1.0 | 512 | 51 | 1.9 | 0 | 0 | 0 |
| qwen2.5:7b | Search by words and meaning, then write | 1.0 | 524 | 44 | 1.7 | 0 | 0 | 0 |
| qwen2.5:7b | Agent that looks around | 5.7 | 3,902 | 157 | 6.5 | 0 | 0 | 0 |
| gemma4:12b | Paste everything | 1.0 | 9,370 | 74 | 2.2 | 0 | 0 | 0 |
| gemma4:12b | Search by meaning, then write | 1.0 | 546 | 56 | 1.6 | 0 | 0 | 0 |
| gemma4:12b | Search by words and meaning, then write | 1.0 | 559 | 48 | 1.4 | 0 | 0 | 0 |
| gemma4:12b | Agent that looks around | 4.8 | 5,123 | 192 | 7.1 | 0 | 2 | 0 |
| qwen3.8:27b | Paste everything | 1.0 | 9,273 | 77 | 3.3 | 0 | 0 | 0 |
| qwen3.8:27b | Search by meaning, then write | 1.0 | 536 | 79 | 4.1 | 0 | 1 | 0 |
| qwen3.8:27b | Search by words and meaning, then write | 1.0 | 548 | 58 | 2.5 | 0 | 0 | 0 |
| qwen3.8:27b | Agent that looks around | 4.1 | 5,120 | 240 | 16.4 | 0 | 0 | 0 |
| claude-opus-5-5 | Paste everything | 1.0 | 13,090 | 112 | 1.5 | 0 | 0 | 0 |
| claude-opus-5-5 | Search by meaning, then write | 1.0 | 964 | 158 | 1.8 | 0 | 0 | 0 |
| claude-opus-5-5 | Search by words and meaning, then write | 1.0 | 981 | 161 | 1.9 | 0 | 0 | 0 |
| claude-opus-5-5 | Agent that looks around | 3.7 | 6,888 | 427 | 5.8 | 0 | 0 | 0 |

## Part B: the same designs on 600 pages

Right answers, by kind of question:

| Model | Design | Runs | Right | Exact words | Other words | List | Old page | No answer | Counted right, but said not found |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Paste everything | does not fit: about 73,426 tokens needed, the model reads 32,768 |  |  |  |  |  |  |  |
| qwen2.5:7b | Search by meaning, then write | 60 | 35 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 2 of 12 | 9 of 12 | 0 |
| qwen2.5:7b | Search by words and meaning, then write | 60 | 28 of 60 | 12 of 12 | 2 of 12 | 0 of 12 | 2 of 12 | 12 of 12 | 0 |
| qwen2.5:7b | Agent that looks around | 60 | 9 of 60 | 3 of 12 | 0 of 12 | 0 of 12 | 0 of 12 | 6 of 12 | 0 |
| gemma4:12b | Paste everything | 60 | 39 of 60 | 12 of 12 | 12 of 12 | 4 of 12 | 11 of 12 | 0 of 12 | 0 |
| gemma4:12b | Search by meaning, then write | 60 | 48 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| gemma4:12b | Search by words and meaning, then write | 60 | 39 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| gemma4:12b | Agent that looks around | 60 | 40 of 60 | 12 of 12 | 7 of 12 | 12 of 12 | 9 of 12 | 0 of 12 | 0 |
| claude-opus-5-5 | Paste everything | 60 | 60 of 60 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 0 |
| claude-opus-5-5 | Search by meaning, then write | 60 | 48 of 60 | 12 of 12 | 12 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 12 |
| claude-opus-5-5 | Search by words and meaning, then write | 60 | 39 of 60 | 12 of 12 | 3 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 12 |
| claude-opus-5-5 | Agent that looks around | 60 | 56 of 60 | 12 of 12 | 9 of 12 | 12 of 12 | 11 of 12 | 12 of 12 | 0 |

Citations, counted over the same runs:

| Model | Design | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page (questions with an answer) | Old page: right yes or no |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Search by meaning, then write | 38 | 5 | 0 | 2 | 15 | 0 | 28 of 48 | 0 of 12 |
| qwen2.5:7b | Search by words and meaning, then write | 31 | 0 | 0 | 0 | 29 | 0 | 19 of 48 | 1 of 12 |
| qwen2.5:7b | Agent that looks around | 10 | 0 | 0 | 0 | 20 | 30 | 4 of 48 | 1 of 12 |
| gemma4:12b | Paste everything | 50 | 6 | 4 | 0 | 0 | 0 | 38 of 48 | 7 of 12 |
| gemma4:12b | Search by meaning, then write | 48 | 0 | 0 | 0 | 12 | 0 | 36 of 48 | 12 of 12 |
| gemma4:12b | Search by words and meaning, then write | 40 | 0 | 0 | 0 | 20 | 0 | 27 of 48 | 9 of 12 |
| gemma4:12b | Agent that looks around | 39 | 1 | 0 | 0 | 0 | 20 | 40 of 48 | 9 of 12 |
| claude-opus-5-5 | Paste everything | 48 | 0 | 0 | 0 | 12 | 0 | 45 of 48 | 12 of 12 |
| claude-opus-5-5 | Search by meaning, then write | 25 | 0 | 0 | 0 | 35 | 0 | 24 of 48 | 0 of 12 |
| claude-opus-5-5 | Search by words and meaning, then write | 16 | 0 | 0 | 0 | 44 | 0 | 15 of 48 | 0 of 12 |
| claude-opus-5-5 | Agent that looks around | 44 | 0 | 0 | 0 | 12 | 4 | 44 of 48 | 11 of 12 |

What a run cost, and the checks on the server:

| Model | Design | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) | Runs with a prompt cut | Runs with a reply cut | Runs with a server error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Search by meaning, then write | 1.0 | 487 | 53 | 2.0 | 0 | 0 | 0 |
| qwen2.5:7b | Search by words and meaning, then write | 1.0 | 490 | 43 | 1.6 | 0 | 0 | 0 |
| qwen2.5:7b | Agent that looks around | 5.7 | 4,125 | 163 | 6.2 | 0 | 0 | 0 |
| gemma4:12b | Paste everything | 1.0 | 81,243 | 72 | 3.8 | 60 | 0 | 0 |
| gemma4:12b | Search by meaning, then write | 1.0 | 522 | 55 | 1.4 | 0 | 0 | 0 |
| gemma4:12b | Search by words and meaning, then write | 1.0 | 526 | 48 | 1.4 | 0 | 0 | 0 |
| gemma4:12b | Agent that looks around | 6.1 | 15,821 | 219 | 10.9 | 0 | 2 | 0 |
| claude-opus-5-5 | Paste everything | 1.0 | 115,806 | 126 | 3.2 | 0 | 0 | 0 |
| claude-opus-5-5 | Search by meaning, then write | 1.0 | 931 | 160 | 2.0 | 0 | 0 | 0 |
| claude-opus-5-5 | Search by words and meaning, then write | 1.0 | 933 | 160 | 2.1 | 0 | 0 | 0 |
| claude-opus-5-5 | Agent that looks around | 4.9 | 19,353 | 515 | 7.7 | 0 | 0 | 0 |

## Part B: the same designs on 6,000 pages

Right answers, by kind of question:

| Model | Design | Runs | Right | Exact words | Other words | List | Old page | No answer | Counted right, but said not found |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Paste everything | does not fit: about 743,294 tokens needed, the model reads 32,768 |  |  |  |  |  |  |  |
| qwen2.5:7b | Search by meaning, then write | 60 | 29 of 60 | 12 of 12 | 6 of 12 | 0 of 12 | 2 of 12 | 9 of 12 | 0 |
| qwen2.5:7b | Search by words and meaning, then write | 60 | 30 of 60 | 12 of 12 | 5 of 12 | 0 of 12 | 1 of 12 | 12 of 12 | 0 |
| qwen2.5:7b | Agent that looks around | 60 | 8 of 60 | 2 of 12 | 0 of 12 | 0 of 12 | 0 of 12 | 6 of 12 | 0 |
| gemma4:12b | Paste everything | does not fit: about 799,574 tokens needed, the model reads 262,144 |  |  |  |  |  |  |  |
| gemma4:12b | Search by meaning, then write | 60 | 42 of 60 | 12 of 12 | 6 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| gemma4:12b | Search by words and meaning, then write | 60 | 42 of 60 | 12 of 12 | 6 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 0 |
| gemma4:12b | Agent that looks around | 60 | 37 of 60 | 12 of 12 | 4 of 12 | 12 of 12 | 9 of 12 | 0 of 12 | 0 |
| claude-opus-5-5 | Paste everything | does not fit: about 1,190,118 tokens needed, the model reads 1,000,000 |  |  |  |  |  |  |  |
| claude-opus-5-5 | Search by meaning, then write | 60 | 41 of 60 | 12 of 12 | 6 of 12 | 0 of 12 | 11 of 12 | 12 of 12 | 11 |
| claude-opus-5-5 | Search by words and meaning, then write | 60 | 42 of 60 | 12 of 12 | 6 of 12 | 0 of 12 | 12 of 12 | 12 of 12 | 12 |
| claude-opus-5-5 | Agent that looks around | 60 | 55 of 60 | 12 of 12 | 8 of 12 | 12 of 12 | 11 of 12 | 12 of 12 | 0 |

Citations, counted over the same runs:

| Model | Design | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page (questions with an answer) | Old page: right yes or no |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Search by meaning, then write | 33 | 5 | 0 | 1 | 21 | 0 | 23 of 48 | 0 of 12 |
| qwen2.5:7b | Search by words and meaning, then write | 27 | 0 | 0 | 1 | 32 | 0 | 19 of 48 | 1 of 12 |
| qwen2.5:7b | Agent that looks around | 10 | 0 | 0 | 0 | 21 | 29 | 3 of 48 | 1 of 12 |
| gemma4:12b | Search by meaning, then write | 42 | 0 | 0 | 0 | 18 | 0 | 30 of 48 | 12 of 12 |
| gemma4:12b | Search by words and meaning, then write | 42 | 0 | 0 | 0 | 18 | 0 | 30 of 48 | 9 of 12 |
| gemma4:12b | Agent that looks around | 35 | 2 | 0 | 0 | 0 | 23 | 36 of 48 | 9 of 12 |
| claude-opus-5-5 | Search by meaning, then write | 19 | 0 | 0 | 0 | 41 | 0 | 18 of 48 | 0 of 12 |
| claude-opus-5-5 | Search by words and meaning, then write | 21 | 0 | 0 | 0 | 39 | 0 | 18 of 48 | 0 of 12 |
| claude-opus-5-5 | Agent that looks around | 43 | 0 | 0 | 0 | 12 | 5 | 43 of 48 | 11 of 12 |

What a run cost, and the checks on the server:

| Model | Design | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) | Runs with a prompt cut | Runs with a reply cut | Runs with a server error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Search by meaning, then write | 1.0 | 483 | 48 | 2.4 | 0 | 0 | 0 |
| qwen2.5:7b | Search by words and meaning, then write | 1.0 | 484 | 40 | 2.1 | 0 | 0 | 0 |
| qwen2.5:7b | Agent that looks around | 5.7 | 4,120 | 159 | 6.3 | 0 | 0 | 0 |
| gemma4:12b | Search by meaning, then write | 1.0 | 517 | 50 | 2.3 | 0 | 0 | 0 |
| gemma4:12b | Search by words and meaning, then write | 1.0 | 519 | 52 | 3.2 | 0 | 0 | 0 |
| gemma4:12b | Agent that looks around | 6.3 | 21,181 | 199 | 16.9 | 1 | 0 | 1 |
| claude-opus-5-5 | Search by meaning, then write | 1.0 | 927 | 165 | 2.3 | 0 | 0 | 0 |
| claude-opus-5-5 | Search by words and meaning, then write | 1.0 | 921 | 151 | 2.2 | 0 | 0 | 0 |
| claude-opus-5-5 | Agent that looks around | 5.5 | 28,095 | 574 | 9.7 | 0 | 0 | 0 |

## Part B, split by kind of question

60 pages:

| Model | Design | Kind of question | Right | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | Paste everything | exact words | 11 of 12 | 8 | 4 | 0 | 0 | 0 | 0 | 10 | 1.0 | 8,553 | 53 | 1.4 |
| llama3.2:3b | Paste everything | other words | 9 of 12 | 6 | 4 | 0 | 2 | 0 | 0 | 4 | 1.0 | 8,560 | 95 | 2.4 |
| llama3.2:3b | Paste everything | list | 0 of 12 | 10 | 2 | 0 | 0 | 0 | 0 | 6 | 1.0 | 8,552 | 106 | 1.8 |
| llama3.2:3b | Paste everything | old page | 7 of 12 | 3 | 0 | 2 | 3 | 4 | 0 | 3 | 1.0 | 8,564 | 66 | 1.5 |
| llama3.2:3b | Paste everything | no answer | 10 of 12 | 0 | 2 | 0 | 0 | 10 | 0 |  | 1.0 | 8,554 | 52 | 1.4 |
| llama3.2:3b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 505 | 56 | 0.9 |
| llama3.2:3b | Search by meaning, then write | other words | 12 of 12 | 6 | 3 | 0 | 0 | 3 | 0 | 6 | 1.0 | 525 | 64 | 0.9 |
| llama3.2:3b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 508 | 56 | 0.9 |
| llama3.2:3b | Search by meaning, then write | old page | 2 of 12 | 1 | 0 | 1 | 0 | 10 | 0 | 1 | 1.0 | 536 | 44 | 0.9 |
| llama3.2:3b | Search by meaning, then write | no answer | 11 of 12 | 0 | 0 | 0 | 1 | 11 | 0 |  | 1.0 | 498 | 39 | 0.7 |
| llama3.2:3b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 490 | 56 | 1.2 |
| llama3.2:3b | Search by words and meaning, then write | other words | 3 of 12 | 5 | 0 | 0 | 0 | 7 | 0 | 3 | 1.0 | 566 | 54 | 1.1 |
| llama3.2:3b | Search by words and meaning, then write | list | 0 of 12 | 11 | 1 | 0 | 0 | 0 | 0 | 0 | 1.0 | 540 | 54 | 1.1 |
| llama3.2:3b | Search by words and meaning, then write | old page | 4 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 522 | 51 | 1.0 |
| llama3.2:3b | Search by words and meaning, then write | no answer | 10 of 12 | 2 | 0 | 0 | 0 | 10 | 0 |  | 1.0 | 517 | 45 | 0.9 |
| llama3.2:3b | Agent that looks around | exact words | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 8.0 | 4,756 | 199 | 4.8 |
| llama3.2:3b | Agent that looks around | other words | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 8.0 | 4,573 | 185 | 4.5 |
| llama3.2:3b | Agent that looks around | list | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 8.0 | 4,773 | 198 | 4.6 |
| llama3.2:3b | Agent that looks around | old page | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 8.0 | 4,756 | 167 | 4.5 |
| llama3.2:3b | Agent that looks around | no answer | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 |  | 8.0 | 4,675 | 170 | 4.3 |
| qwen2.5:7b | Paste everything | exact words | 12 of 12 | 3 | 9 | 0 | 0 | 0 | 0 | 12 | 1.0 | 8,707 | 54 | 2.1 |
| qwen2.5:7b | Paste everything | other words | 6 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 8,714 | 39 | 1.5 |
| qwen2.5:7b | Paste everything | list | 0 of 12 | 10 | 1 | 0 | 1 | 0 | 0 | 4 | 1.0 | 8,706 | 49 | 1.9 |
| qwen2.5:7b | Paste everything | old page | 4 of 12 | 5 | 0 | 0 | 1 | 6 | 0 | 5 | 1.0 | 8,720 | 47 | 1.8 |
| qwen2.5:7b | Paste everything | no answer | 4 of 12 | 4 | 3 | 0 | 1 | 4 | 0 |  | 1.0 | 8,708 | 48 | 2.2 |
| qwen2.5:7b | Search by meaning, then write | exact words | 12 of 12 | 11 | 0 | 0 | 1 | 0 | 0 | 11 | 1.0 | 513 | 61 | 1.9 |
| qwen2.5:7b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 516 | 69 | 2.2 |
| qwen2.5:7b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 497 | 58 | 2.0 |
| qwen2.5:7b | Search by meaning, then write | old page | 1 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 536 | 31 | 1.5 |
| qwen2.5:7b | Search by meaning, then write | no answer | 9 of 12 | 0 | 3 | 0 | 0 | 9 | 0 |  | 1.0 | 499 | 34 | 1.3 |
| qwen2.5:7b | Search by words and meaning, then write | exact words | 12 of 12 | 11 | 0 | 0 | 1 | 0 | 0 | 11 | 1.0 | 495 | 61 | 2.0 |
| qwen2.5:7b | Search by words and meaning, then write | other words | 3 of 12 | 2 | 3 | 0 | 0 | 7 | 0 | 3 | 1.0 | 556 | 37 | 1.6 |
| qwen2.5:7b | Search by words and meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 530 | 54 | 1.9 |
| qwen2.5:7b | Search by words and meaning, then write | old page | 0 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 522 | 31 | 1.0 |
| qwen2.5:7b | Search by words and meaning, then write | no answer | 9 of 12 | 3 | 0 | 0 | 0 | 9 | 0 |  | 1.0 | 517 | 37 | 1.2 |
| qwen2.5:7b | Agent that looks around | exact words | 3 of 12 | 2 | 1 | 0 | 0 | 0 | 9 | 3 | 6.9 | 5,016 | 187 | 7.0 |
| qwen2.5:7b | Agent that looks around | other words | 0 of 12 | 1 | 0 | 0 | 0 | 4 | 7 | 0 | 7.0 | 4,860 | 181 | 7.2 |
| qwen2.5:7b | Agent that looks around | list | 0 of 12 | 5 | 0 | 0 | 0 | 4 | 3 | 0 | 4.2 | 2,737 | 129 | 4.2 |
| qwen2.5:7b | Agent that looks around | old page | 0 of 12 | 1 | 0 | 0 | 0 | 7 | 4 | 1 | 5.1 | 3,436 | 157 | 4.7 |
| qwen2.5:7b | Agent that looks around | no answer | 6 of 12 | 0 | 0 | 0 | 0 | 6 | 6 |  | 5.2 | 3,461 | 132 | 4.0 |
| gemma4:12b | Paste everything | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 9,366 | 67 | 2.0 |
| gemma4:12b | Paste everything | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 9,374 | 70 | 2.3 |
| gemma4:12b | Paste everything | list | 3 of 12 | 9 | 3 | 0 | 0 | 0 | 0 | 4 | 1.0 | 9,365 | 76 | 2.0 |
| gemma4:12b | Paste everything | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 9,379 | 84 | 2.6 |
| gemma4:12b | Paste everything | no answer | 2 of 12 | 10 | 0 | 0 | 0 | 2 | 0 |  | 1.0 | 9,367 | 71 | 2.2 |
| gemma4:12b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 544 | 63 | 1.7 |
| gemma4:12b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 550 | 66 | 2.0 |
| gemma4:12b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 530 | 52 | 1.2 |
| gemma4:12b | Search by meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 575 | 73 | 1.6 |
| gemma4:12b | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 533 | 24 | 1.1 |
| gemma4:12b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 526 | 63 | 1.3 |
| gemma4:12b | Search by words and meaning, then write | other words | 3 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 591 | 34 | 1.8 |
| gemma4:12b | Search by words and meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 564 | 52 | 1.0 |
| gemma4:12b | Search by words and meaning, then write | old page | 11 of 12 | 10 | 0 | 0 | 0 | 1 | 1 | 10 | 1.0 | 562 | 66 | 1.4 |
| gemma4:12b | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 551 | 24 | 0.9 |
| gemma4:12b | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.5 | 3,115 | 118 | 2.8 |
| gemma4:12b | Agent that looks around | other words | 11 of 12 | 11 | 0 | 0 | 0 | 0 | 1 | 11 | 3.8 | 3,707 | 125 | 4.0 |
| gemma4:12b | Agent that looks around | list | 12 of 12 | 8 | 4 | 0 | 0 | 0 | 0 | 8 | 4.5 | 4,353 | 308 | 9.8 |
| gemma4:12b | Agent that looks around | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 4.4 | 4,209 | 153 | 5.8 |
| gemma4:12b | Agent that looks around | no answer | 2 of 12 | 0 | 0 | 0 | 0 | 2 | 10 |  | 8.0 | 10,231 | 255 | 10.6 |
| qwen3.8:27b | Paste everything | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 9,269 | 66 | 6.3 |
| qwen3.8:27b | Paste everything | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 9,276 | 80 | 3.2 |
| qwen3.8:27b | Paste everything | list | 10 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 6 | 1.0 | 9,268 | 121 | 4.7 |
| qwen3.8:27b | Paste everything | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 9,282 | 85 | 3.2 |
| qwen3.8:27b | Paste everything | no answer | 11 of 12 | 1 | 0 | 0 | 0 | 11 | 0 |  | 1.0 | 9,270 | 34 | 1.4 |
| qwen3.8:27b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 533 | 69 | 6.4 |
| qwen3.8:27b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 542 | 77 | 4.6 |
| qwen3.8:27b | Search by meaning, then write | list | 0 of 12 | 10 | 0 | 0 | 0 | 2 | 0 | 0 | 1.0 | 522 | 54 | 2.0 |
| qwen3.8:27b | Search by meaning, then write | old page | 10 of 12 | 10 | 0 | 1 | 0 | 0 | 1 | 10 | 1.0 | 562 | 170 | 3.5 |
| qwen3.8:27b | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 520 | 24 | 1.4 |
| qwen3.8:27b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 516 | 69 | 2.2 |
| qwen3.8:27b | Search by words and meaning, then write | other words | 3 of 12 | 4 | 0 | 0 | 0 | 8 | 0 | 3 | 1.0 | 583 | 42 | 1.7 |
| qwen3.8:27b | Search by words and meaning, then write | list | 0 of 12 | 11 | 0 | 0 | 0 | 1 | 0 | 0 | 1.0 | 556 | 59 | 2.4 |
| qwen3.8:27b | Search by words and meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 547 | 93 | 4.0 |
| qwen3.8:27b | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 540 | 26 | 1.6 |
| qwen3.8:27b | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 2.9 | 2,996 | 161 | 13.4 |
| qwen3.8:27b | Agent that looks around | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.3 | 3,675 | 214 | 13.9 |
| qwen3.8:27b | Agent that looks around | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 10 | 4.2 | 4,789 | 261 | 18.1 |
| qwen3.8:27b | Agent that looks around | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.7 | 4,280 | 268 | 16.1 |
| qwen3.8:27b | Agent that looks around | no answer | 9 of 12 | 0 | 0 | 0 | 0 | 9 | 3 |  | 6.3 | 9,859 | 294 | 27.3 |
| claude-opus-5-5 | Paste everything | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 13,086 | 84 | 1.4 |
| claude-opus-5-5 | Paste everything | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 13,093 | 118 | 1.4 |
| claude-opus-5-5 | Paste everything | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 13,085 | 162 | 1.6 |
| claude-opus-5-5 | Paste everything | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 13,099 | 114 | 1.5 |
| claude-opus-5-5 | Paste everything | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 13,088 | 83 | 1.2 |
| claude-opus-5-5 | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 954 | 88 | 1.6 |
| claude-opus-5-5 | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 968 | 108 | 1.6 |
| claude-opus-5-5 | Search by meaning, then write | list | 0 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 0 | 1.0 | 947 | 236 | 3.0 |
| claude-opus-5-5 | Search by meaning, then write | old page | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 990 | 271 | 3.1 |
| claude-opus-5-5 | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 958 | 87 | 1.4 |
| claude-opus-5-5 | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 934 | 87 | 1.3 |
| claude-opus-5-5 | Search by words and meaning, then write | other words | 3 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 1,022 | 122 | 2.1 |
| claude-opus-5-5 | Search by words and meaning, then write | list | 0 of 12 | 2 | 0 | 0 | 0 | 10 | 0 | 0 | 1.0 | 991 | 221 | 2.7 |
| claude-opus-5-5 | Search by words and meaning, then write | old page | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 966 | 297 | 3.7 |
| claude-opus-5-5 | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 989 | 75 | 1.6 |
| claude-opus-5-5 | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.0 | 4,750 | 321 | 4.5 |
| claude-opus-5-5 | Agent that looks around | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 4.0 | 7,440 | 440 | 6.5 |
| claude-opus-5-5 | Agent that looks around | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 4.0 | 7,360 | 509 | 6.8 |
| claude-opus-5-5 | Agent that looks around | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.3 | 6,092 | 390 | 4.6 |
| claude-opus-5-5 | Agent that looks around | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 4.3 | 8,800 | 473 | 6.8 |

600 pages:

| Model | Design | Kind of question | Right | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Search by meaning, then write | exact words | 12 of 12 | 11 | 0 | 0 | 1 | 0 | 0 | 11 | 1.0 | 477 | 61 | 2.5 |
| qwen2.5:7b | Search by meaning, then write | other words | 12 of 12 | 11 | 0 | 0 | 1 | 0 | 0 | 11 | 1.0 | 486 | 69 | 2.4 |
| qwen2.5:7b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 480 | 58 | 2.1 |
| qwen2.5:7b | Search by meaning, then write | old page | 2 of 12 | 4 | 2 | 0 | 0 | 6 | 0 | 6 | 1.0 | 532 | 44 | 1.9 |
| qwen2.5:7b | Search by meaning, then write | no answer | 9 of 12 | 0 | 3 | 0 | 0 | 9 | 0 |  | 1.0 | 462 | 34 | 1.1 |
| qwen2.5:7b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 485 | 61 | 2.2 |
| qwen2.5:7b | Search by words and meaning, then write | other words | 2 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 496 | 35 | 1.2 |
| qwen2.5:7b | Search by words and meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 483 | 58 | 2.1 |
| qwen2.5:7b | Search by words and meaning, then write | old page | 2 of 12 | 4 | 0 | 0 | 0 | 8 | 0 | 4 | 1.0 | 524 | 38 | 1.6 |
| qwen2.5:7b | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 460 | 23 | 0.9 |
| qwen2.5:7b | Agent that looks around | exact words | 3 of 12 | 3 | 0 | 0 | 0 | 1 | 8 | 3 | 6.7 | 5,071 | 182 | 6.4 |
| qwen2.5:7b | Agent that looks around | other words | 0 of 12 | 1 | 0 | 0 | 0 | 3 | 8 | 0 | 7.0 | 4,864 | 184 | 6.5 |
| qwen2.5:7b | Agent that looks around | list | 0 of 12 | 5 | 0 | 0 | 0 | 3 | 4 | 0 | 4.7 | 3,851 | 159 | 4.8 |
| qwen2.5:7b | Agent that looks around | old page | 0 of 12 | 1 | 0 | 0 | 0 | 7 | 4 | 1 | 5.0 | 3,380 | 155 | 4.4 |
| qwen2.5:7b | Agent that looks around | no answer | 6 of 12 | 0 | 0 | 0 | 0 | 6 | 6 |  | 5.2 | 3,461 | 132 | 4.2 |
| gemma4:12b | Paste everything | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 81,239 | 60 | 30.1 |
| gemma4:12b | Paste everything | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 81,246 | 67 | 3.6 |
| gemma4:12b | Paste everything | list | 4 of 12 | 10 | 2 | 0 | 0 | 0 | 0 | 3 | 1.0 | 81,238 | 75 | 4.3 |
| gemma4:12b | Paste everything | old page | 11 of 12 | 11 | 0 | 1 | 0 | 0 | 0 | 11 | 1.0 | 81,252 | 88 | 3.9 |
| gemma4:12b | Paste everything | no answer | 0 of 12 | 5 | 4 | 3 | 0 | 0 | 0 |  | 1.0 | 81,240 | 71 | 3.3 |
| gemma4:12b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 512 | 59 | 1.3 |
| gemma4:12b | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 520 | 67 | 1.5 |
| gemma4:12b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 512 | 52 | 1.2 |
| gemma4:12b | Search by meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 571 | 68 | 1.5 |
| gemma4:12b | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 496 | 31 | 1.2 |
| gemma4:12b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 520 | 60 | 1.6 |
| gemma4:12b | Search by words and meaning, then write | other words | 3 of 12 | 4 | 0 | 0 | 0 | 8 | 0 | 3 | 1.0 | 529 | 34 | 1.4 |
| gemma4:12b | Search by words and meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 519 | 52 | 1.3 |
| gemma4:12b | Search by words and meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 566 | 71 | 1.7 |
| gemma4:12b | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 494 | 25 | 0.9 |
| gemma4:12b | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.6 | 7,370 | 116 | 4.8 |
| gemma4:12b | Agent that looks around | other words | 7 of 12 | 7 | 0 | 0 | 0 | 0 | 5 | 7 | 6.6 | 17,806 | 160 | 9.9 |
| gemma4:12b | Agent that looks around | list | 12 of 12 | 11 | 1 | 0 | 0 | 0 | 0 | 12 | 5.9 | 14,286 | 269 | 10.1 |
| gemma4:12b | Agent that looks around | old page | 9 of 12 | 9 | 0 | 0 | 0 | 0 | 3 | 9 | 6.2 | 17,459 | 346 | 14.8 |
| gemma4:12b | Agent that looks around | no answer | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 |  | 8.0 | 22,183 | 202 | 13.1 |
| claude-opus-5-5 | Paste everything | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 115,802 | 84 | 3.5 |
| claude-opus-5-5 | Paste everything | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 115,809 | 124 | 3.2 |
| claude-opus-5-5 | Paste everything | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 9 | 1.0 | 115,801 | 187 | 3.1 |
| claude-opus-5-5 | Paste everything | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 115,815 | 116 | 2.8 |
| claude-opus-5-5 | Paste everything | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 115,804 | 120 | 3.4 |
| claude-opus-5-5 | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 911 | 89 | 1.5 |
| claude-opus-5-5 | Search by meaning, then write | other words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 920 | 108 | 1.7 |
| claude-opus-5-5 | Search by meaning, then write | list | 0 of 12 | 1 | 0 | 0 | 0 | 11 | 0 | 0 | 1.0 | 930 | 240 | 2.8 |
| claude-opus-5-5 | Search by meaning, then write | old page | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 983 | 291 | 3.4 |
| claude-opus-5-5 | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 910 | 73 | 1.6 |
| claude-opus-5-5 | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 925 | 88 | 1.4 |
| claude-opus-5-5 | Search by words and meaning, then write | other words | 3 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 3 | 1.0 | 934 | 126 | 1.9 |
| claude-opus-5-5 | Search by words and meaning, then write | list | 0 of 12 | 1 | 0 | 0 | 0 | 11 | 0 | 0 | 1.0 | 936 | 209 | 2.8 |
| claude-opus-5-5 | Search by words and meaning, then write | old page | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 970 | 270 | 3.2 |
| claude-opus-5-5 | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 899 | 110 | 1.6 |
| claude-opus-5-5 | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.2 | 9,102 | 328 | 5.1 |
| claude-opus-5-5 | Agent that looks around | other words | 9 of 12 | 9 | 0 | 0 | 0 | 0 | 3 | 9 | 5.6 | 24,492 | 549 | 12.2 |
| claude-opus-5-5 | Agent that looks around | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 4.8 | 17,830 | 551 | 7.4 |
| claude-opus-5-5 | Agent that looks around | old page | 11 of 12 | 11 | 0 | 0 | 0 | 0 | 1 | 11 | 4.9 | 21,781 | 540 | 7.9 |
| claude-opus-5-5 | Agent that looks around | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 5.8 | 23,560 | 605 | 8.7 |

6,000 pages:

| Model | Design | Kind of question | Right | Line found | Line not found | Old version | No such source | Said not found | No usable answer | Cited the right page | Model calls per run | Tokens in per run | Tokens out per run | Seconds per run (middle run) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen2.5:7b | Search by meaning, then write | exact words | 12 of 12 | 11 | 0 | 0 | 1 | 0 | 0 | 11 | 1.0 | 478 | 60 | 2.8 |
| qwen2.5:7b | Search by meaning, then write | other words | 6 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 476 | 43 | 2.2 |
| qwen2.5:7b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 466 | 57 | 2.4 |
| qwen2.5:7b | Search by meaning, then write | old page | 2 of 12 | 4 | 2 | 0 | 0 | 6 | 0 | 6 | 1.0 | 532 | 44 | 2.4 |
| qwen2.5:7b | Search by meaning, then write | no answer | 9 of 12 | 0 | 3 | 0 | 0 | 9 | 0 |  | 1.0 | 462 | 34 | 1.7 |
| qwen2.5:7b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 476 | 60 | 3.0 |
| qwen2.5:7b | Search by words and meaning, then write | other words | 5 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 482 | 44 | 2.1 |
| qwen2.5:7b | Search by words and meaning, then write | list | 0 of 12 | 8 | 0 | 0 | 1 | 3 | 0 | 0 | 1.0 | 480 | 46 | 2.2 |
| qwen2.5:7b | Search by words and meaning, then write | old page | 1 of 12 | 1 | 0 | 0 | 0 | 11 | 0 | 1 | 1.0 | 524 | 26 | 2.0 |
| qwen2.5:7b | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 456 | 23 | 1.4 |
| qwen2.5:7b | Agent that looks around | exact words | 2 of 12 | 2 | 0 | 0 | 0 | 2 | 8 | 2 | 6.8 | 5,817 | 192 | 7.2 |
| qwen2.5:7b | Agent that looks around | other words | 0 of 12 | 1 | 0 | 0 | 0 | 3 | 8 | 0 | 7.0 | 4,864 | 184 | 6.5 |
| qwen2.5:7b | Agent that looks around | list | 0 of 12 | 6 | 0 | 0 | 0 | 3 | 3 | 0 | 4.2 | 3,079 | 133 | 4.2 |
| qwen2.5:7b | Agent that looks around | old page | 0 of 12 | 1 | 0 | 0 | 0 | 7 | 4 | 1 | 5.0 | 3,380 | 155 | 6.4 |
| qwen2.5:7b | Agent that looks around | no answer | 6 of 12 | 0 | 0 | 0 | 0 | 6 | 6 |  | 5.2 | 3,461 | 132 | 4.3 |
| gemma4:12b | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 512 | 59 | 2.2 |
| gemma4:12b | Search by meaning, then write | other words | 6 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 507 | 45 | 2.3 |
| gemma4:12b | Search by meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 495 | 52 | 2.2 |
| gemma4:12b | Search by meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 571 | 73 | 2.4 |
| gemma4:12b | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 498 | 23 | 1.6 |
| gemma4:12b | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 508 | 60 | 3.2 |
| gemma4:12b | Search by words and meaning, then write | other words | 6 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 514 | 47 | 3.0 |
| gemma4:12b | Search by words and meaning, then write | list | 0 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 514 | 52 | 3.1 |
| gemma4:12b | Search by words and meaning, then write | old page | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 567 | 76 | 4.2 |
| gemma4:12b | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 490 | 22 | 1.9 |
| gemma4:12b | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 3.8 | 10,310 | 119 | 10.7 |
| gemma4:12b | Agent that looks around | other words | 4 of 12 | 4 | 0 | 0 | 0 | 0 | 8 | 4 | 7.1 | 24,876 | 153 | 15.0 |
| gemma4:12b | Agent that looks around | list | 12 of 12 | 10 | 2 | 0 | 0 | 0 | 0 | 11 | 6.6 | 21,220 | 304 | 18.4 |
| gemma4:12b | Agent that looks around | old page | 9 of 12 | 9 | 0 | 0 | 0 | 0 | 3 | 9 | 6.2 | 21,710 | 211 | 17.0 |
| gemma4:12b | Agent that looks around | no answer | 0 of 12 | 0 | 0 | 0 | 0 | 0 | 12 |  | 8.0 | 27,787 | 210 | 21.0 |
| claude-opus-5-5 | Search by meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 917 | 88 | 1.8 |
| claude-opus-5-5 | Search by meaning, then write | other words | 6 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 912 | 111 | 1.9 |
| claude-opus-5-5 | Search by meaning, then write | list | 0 of 12 | 1 | 0 | 0 | 0 | 11 | 0 | 0 | 1.0 | 912 | 239 | 3.2 |
| claude-opus-5-5 | Search by meaning, then write | old page | 11 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 983 | 296 | 3.8 |
| claude-opus-5-5 | Search by meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 910 | 92 | 1.9 |
| claude-opus-5-5 | Search by words and meaning, then write | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 1.0 | 914 | 88 | 1.8 |
| claude-opus-5-5 | Search by words and meaning, then write | other words | 6 of 12 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 1.0 | 918 | 103 | 1.8 |
| claude-opus-5-5 | Search by words and meaning, then write | list | 0 of 12 | 3 | 0 | 0 | 0 | 9 | 0 | 0 | 1.0 | 912 | 206 | 3.1 |
| claude-opus-5-5 | Search by words and meaning, then write | old page | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | 969 | 250 | 3.2 |
| claude-opus-5-5 | Search by words and meaning, then write | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 1.0 | 892 | 110 | 1.9 |
| claude-opus-5-5 | Agent that looks around | exact words | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 4.2 | 17,609 | 413 | 6.2 |
| claude-opus-5-5 | Agent that looks around | other words | 8 of 12 | 8 | 0 | 0 | 0 | 0 | 4 | 8 | 6.6 | 37,576 | 652 | 10.9 |
| claude-opus-5-5 | Agent that looks around | list | 12 of 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12 | 6.0 | 30,560 | 666 | 9.7 |
| claude-opus-5-5 | Agent that looks around | old page | 11 of 12 | 11 | 0 | 0 | 0 | 0 | 1 | 11 | 5.1 | 26,807 | 506 | 7.7 |
| claude-opus-5-5 | Agent that looks around | no answer | 12 of 12 | 0 | 0 | 0 | 0 | 12 | 0 |  | 5.6 | 27,922 | 632 | 10.1 |

## Replies the server could not read

Each of these counted as an empty reply in its run. The text is the server's own.

| Times | What the server said |
| --- | --- |
| 1 | {"error":"invalid arguments in call to tool \"answer\": invalid character 's' after object key:value pair\nrepair failed |
| 1 | {"error":"invalid arguments in call to tool \"answer\": invalid character 'N' looking for beginning of value\nrepair fai |

## Search alone, no model

In how many of the 16 questions that have an answer is the passage that holds the answer among the first five results? The search gets the question as it was asked.

| Pages | Search | Answer passage in the first five | Exact words | Other words | List | Old page |
| --- | --- | --- | --- | --- | --- | --- |
| 60 | words | 8 of 16 | 4 of 4 | 0 of 4 | 0 of 4 | 4 of 4 |
| 60 | meaning | 12 of 16 | 4 of 4 | 4 of 4 | 0 of 4 | 4 of 4 |
| 60 | both | 9 of 16 | 4 of 4 | 1 of 4 | 0 of 4 | 4 of 4 |
| 600 | words | 8 of 16 | 4 of 4 | 0 of 4 | 0 of 4 | 4 of 4 |
| 600 | meaning | 12 of 16 | 4 of 4 | 4 of 4 | 0 of 4 | 4 of 4 |
| 600 | both | 9 of 16 | 4 of 4 | 1 of 4 | 0 of 4 | 4 of 4 |
| 6,000 | words | 8 of 16 | 4 of 4 | 0 of 4 | 0 of 4 | 4 of 4 |
| 6,000 | meaning | 10 of 16 | 4 of 4 | 2 of 4 | 0 of 4 | 4 of 4 |
| 6,000 | both | 10 of 16 | 4 of 4 | 2 of 4 | 0 of 4 | 4 of 4 |

## Compare with everything, timed (timing.py)

| Passages | Seconds for one search |
| --- | --- |
| 100 | 0.004 |
| 1,000 | 0.020 |
| 10,000 | 0.193 |
| 100,000 | 1.937 |

At this rate one search over 1,000,000 passages would take about 19 seconds (worked out from the last row, not measured).

A rough timing: one run, plain Python 3.15.2, no numpy, on one arm64 Mac. 768 random numbers per passage. Lists are reused above 1,000 passages to save memory.

## What the rented model cost

Every local run above cost nothing but time and electricity. `claude-opus-5-5` is paid for by the token: $4.00 for a million tokens in, $20.00 for a million tokens out. Each of its replies was saved with what it cost. Tokens in and out per run are in the tables above. Thinking is part of tokens out, and is billed like them.

| Pages | Design | Runs | Thinking tokens per run | Dollars per run | Dollars for 1,000 such runs | Dollars for these runs |
| --- | --- | --- | --- | --- | --- | --- |
| 60 | Search by meaning, then write | 60 | 65 | 0.0070 | 7.01 | 0.42 |
| 60 | Agent with search by meaning as a tool | 60 | 18 | 0.0253 | 25.26 | 1.52 |
| 60 | Paste everything | 60 | 8 | 0.0546 | 54.61 | 3.28 |
| 60 | Search by words and meaning, then write | 60 | 76 | 0.0071 | 7.13 | 0.43 |
| 60 | Agent that looks around | 60 | 18 | 0.0361 | 36.09 | 2.17 |
| 600 | Search by meaning, then write | 60 | 69 | 0.0069 | 6.93 | 0.42 |
| 600 | Paste everything | 60 | 16 | 0.4658 | 465.75 | 27.95 |
| 600 | Search by words and meaning, then write | 60 | 69 | 0.0069 | 6.94 | 0.42 |
| 600 | Agent that looks around | 60 | 29 | 0.0877 | 87.70 | 5.26 |
| 6,000 | Search by meaning, then write | 60 | 77 | 0.0070 | 7.02 | 0.42 |
| 6,000 | Search by words and meaning, then write | 60 | 60 | 0.0067 | 6.71 | 0.40 |
| 6,000 | Agent that looks around | 60 | 35 | 0.1239 | 123.86 | 7.43 |

All these runs together: $50.10.

## How it was run

- 20 questions, 4 of each kind. Runs per question, design and model (60 pages: 3, 600 pages: 3, 6,000 pages: 3), each with its own seed.
- Thinking is switched off for every local model (think: false in model.py).
- Context length asked for (num_ctx): 4,096 for search then write, 16,384 for the agent with search, 32,768 for the agent that looks around, 32,768 for paste everything. A run counts as "prompt cut" if model.prompt_cut() flags any of its calls.
- At most 6 model calls for the agent with search, 8 for the agent that looks around.
- Embedding model: `nomic-embed-text` 0a109f422b47.
- Models (the runner's name and the first 12 characters of its digest), runner version 0.40.21:

  - `llama3.2:3b` a80c4f17acd5
  - `qwen2.5:7b` 845dbda0ea48
  - `gemma4:12b` c7597fc90b86
  - `qwen3.8:27b` 47951e4a6661

The rented model, `claude-opus-5-5`, ran the same files on the same questions through ../reference/run.py, on 21 December 2026, with version 2.14.0 of the anthropic package, effort set to medium. Four things are different, because its API works that way:

- It takes no seed. Its three runs of a question are three tries, not three seeds.
- It decides for itself when to think before it answers. That cannot be switched off. Thinking counts as tokens out. Its replies may use up to 8,000 tokens, thinking included, where a local reply may use 1,000.
- It reads up to 1,000,000 tokens in one call. Its documentation says a longer prompt gets an error, not a silent cut, so no context length was set and "prompt cut" is always 0. The 6,000 pages were counted with its free token counter and never sent. Its token counts are its own: it counts more tokens than the local models for the same text.
- Its seconds include the trip over the network. They say nothing about the speed of your computer.

