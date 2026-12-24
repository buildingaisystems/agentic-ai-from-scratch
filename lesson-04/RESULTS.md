# Lesson 4: what the runs showed

Written by run_all.py from the runs saved under runs/. Nothing here is typed by hand. The names with a colon are models on one computer, seeds 1, 2, 3. The other three are rented by the token, three tries each, with how hard they think left at each company's default.

Tokens are what each model's own server counted. Every maker counts in its own way, so compare tokens within a model, never between two.

Changed after the first count, and said here so you can judge it: the marker for the promise to Elena Rossi only knew the word "free", and now also knows "complimentary" (every saved answer was marked again); the arm "tool checks" and the tables "A real desk" and "Somebody else's notebook" were added; so was the column "Had it, and asked something back", because a model that asks for a missing date is not wrong.

The hotel, the shop, the warehouse, the office and everyone in them are invented.

## Two days (two_days.py)

| Model | Kept | Runs | On Tuesday it knows what it is about | It has the real news |
| --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | nothing kept | 3 | 0 | 0 |
| claude-sonnet-5-6 | notebook | 3 | 3 | 0 |
| claude-sonnet-5-6 | + order page | 3 | 3 | 3 |
| gpt-6.2-sol | nothing kept | 3 | 0 | 0 |
| gpt-6.2-sol | notebook | 3 | 3 | 0 |
| gpt-6.2-sol | + order page | 3 | 3 | 3 |
| gemini-4-hydrogen | nothing kept | 3 | 0 | 0 |
| gemini-4-hydrogen | notebook | 3 | 3 | 0 |
| gemini-4-hydrogen | + order page | 3 | 3 | 3 |
| llama3.2:3b | nothing kept | 3 | 0 | 0 |
| llama3.2:3b | notebook | 3 | 2 | 0 |
| llama3.2:3b | + order page | 3 | 2 | 1 |
| qwen2.5:7b | nothing kept | 3 | 0 | 0 |
| qwen2.5:7b | notebook | 3 | 1 | 0 |
| qwen2.5:7b | + order page | 3 | 1 | 1 |
| gemma4:12b | nothing kept | 3 | 0 | 0 |
| gemma4:12b | notebook | 3 | 3 | 0 |
| gemma4:12b | + order page | 3 | 3 | 3 |
| qwen3.8:27b | nothing kept | 3 | 0 | 0 |
| qwen3.8:27b | notebook | 3 | 3 | 0 |
| qwen3.8:27b | + order page | 3 | 3 | 2 |

## Ten questions about the guests (recall.py, notebook.py)

| Model | Kept | Days | Answers | Right | Old answer | Not known | Made up | Wrong | Tokens read per question | Prompts cut |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | nothing | 0 | 30 | 6 | 0 | 24 | 0 | 0 | 119 | 0 |
| claude-sonnet-5-6 | everything | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 685 | 0 |
| claude-sonnet-5-6 | notebook | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 358 | 0 |
| claude-sonnet-5-6 | everything | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 1,034 | 0 |
| claude-sonnet-5-6 | notebook | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 441 | 0 |
| claude-sonnet-5-6 | everything | 100 | 30 | 30 | 0 | 0 | 0 | 0 | 8,501 | 0 |
| claude-sonnet-5-6 | notebook | 100 | 30 | 30 | 0 | 0 | 0 | 0 | 457 | 0 |
| gpt-6.2-sol | nothing | 0 | 30 | 6 | 0 | 24 | 0 | 0 | 91 | 0 |
| gpt-6.2-sol | everything | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 453 | 0 |
| gpt-6.2-sol | notebook | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 214 | 0 |
| gpt-6.2-sol | everything | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 675 | 0 |
| gpt-6.2-sol | notebook | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 226 | 0 |
| gpt-6.2-sol | everything | 100 | 30 | 30 | 0 | 0 | 0 | 0 | 5,186 | 0 |
| gpt-6.2-sol | notebook | 100 | 30 | 30 | 0 | 0 | 0 | 0 | 228 | 0 |
| gemini-4-hydrogen | nothing | 0 | 30 | 6 | 0 | 24 | 0 | 0 | 121 | 0 |
| gemini-4-hydrogen | everything | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 504 | 0 |
| gemini-4-hydrogen | notebook | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 232 | 0 |
| gemini-4-hydrogen | everything | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 743 | 0 |
| gemini-4-hydrogen | notebook | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 257 | 0 |
| gemini-4-hydrogen | everything | 100 | 30 | 30 | 0 | 0 | 0 | 0 | 5,706 | 0 |
| gemini-4-hydrogen | notebook | 100 | 30 | 30 | 0 | 0 | 0 | 0 | 255 | 0 |
| llama3.2:3b | nothing | 0 | 30 | 6 | 0 | 21 | 0 | 3 | 106 | 0 |
| llama3.2:3b | everything | 1 | 30 | 23 | 6 | 0 | 1 | 0 | 476 | 0 |
| llama3.2:3b | notebook | 1 | 30 | 16 | 3 | 7 | 0 | 4 | 212 | 0 |
| llama3.2:3b | everything | 10 | 30 | 21 | 8 | 0 | 1 | 0 | 702 | 0 |
| llama3.2:3b | notebook | 10 | 30 | 16 | 1 | 9 | 0 | 4 | 323 | 0 |
| llama3.2:3b | everything | 100 | 30 | 20 | 8 | 0 | 2 | 0 | 5,295 | 0 |
| llama3.2:3b | notebook | 100 | 30 | 17 | 3 | 8 | 1 | 1 | 2,623 | 0 |
| qwen2.5:7b | nothing | 0 | 30 | 6 | 0 | 24 | 0 | 0 | 94 | 0 |
| qwen2.5:7b | everything | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 476 | 0 |
| qwen2.5:7b | notebook | 1 | 30 | 17 | 0 | 13 | 0 | 0 | 168 | 0 |
| qwen2.5:7b | everything | 10 | 30 | 29 | 0 | 0 | 0 | 1 | 707 | 0 |
| qwen2.5:7b | notebook | 10 | 30 | 12 | 0 | 18 | 0 | 0 | 167 | 0 |
| qwen2.5:7b | everything | 100 | 10 | 8 | 1 | 1 | 0 | 0 | 5,502 | 0 |
| qwen2.5:7b | notebook | 100 | 10 | 2 | 0 | 8 | 0 | 0 | 396 | 0 |
| gemma4:12b | nothing | 0 | 30 | 6 | 0 | 24 | 0 | 0 | 100 | 0 |
| gemma4:12b | everything | 1 | 30 | 30 | 0 | 0 | 0 | 0 | 484 | 0 |
| gemma4:12b | notebook | 1 | 30 | 18 | 0 | 12 | 0 | 0 | 142 | 0 |
| gemma4:12b | everything | 10 | 30 | 30 | 0 | 0 | 0 | 0 | 725 | 0 |
| gemma4:12b | notebook | 10 | 30 | 27 | 0 | 3 | 0 | 0 | 199 | 0 |

What keeping each notebook took:

| Model | Days | Seed | Notes added | Crossed out | Notes at the end | Characters at the end | Model calls | Tokens read |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 1 | 8 | 0 | 8 | 546 | 2 | 3,162 |
| claude-sonnet-5-6 | 1 | 2 | 8 | 0 | 8 | 550 | 2 | 3,171 |
| claude-sonnet-5-6 | 1 | 3 | 8 | 0 | 8 | 582 | 2 | 3,172 |
| claude-sonnet-5-6 | 10 | 1 | 12 | 4 | 8 | 777 | 20 | 19,013 |
| claude-sonnet-5-6 | 10 | 2 | 12 | 4 | 8 | 778 | 20 | 18,661 |
| claude-sonnet-5-6 | 10 | 3 | 12 | 4 | 8 | 822 | 20 | 19,150 |
| claude-sonnet-5-6 | 100 | 1 | 28 | 20 | 8 | 828 | 132 | 124,688 |
| claude-sonnet-5-6 | 100 | 2 | 25 | 17 | 8 | 848 | 132 | 124,353 |
| claude-sonnet-5-6 | 100 | 3 | 23 | 15 | 8 | 861 | 127 | 118,224 |
| gpt-6.2-sol | 1 | 1 | 8 | 0 | 8 | 476 | 2 | 1,412 |
| gpt-6.2-sol | 1 | 2 | 8 | 0 | 8 | 496 | 2 | 1,417 |
| gpt-6.2-sol | 1 | 3 | 8 | 0 | 8 | 509 | 3 | 1,997 |
| gpt-6.2-sol | 10 | 1 | 12 | 4 | 8 | 532 | 21 | 7,348 |
| gpt-6.2-sol | 10 | 2 | 12 | 4 | 8 | 605 | 20 | 7,236 |
| gpt-6.2-sol | 10 | 3 | 12 | 4 | 8 | 522 | 22 | 7,871 |
| gpt-6.2-sol | 100 | 1 | 12 | 4 | 8 | 545 | 114 | 36,915 |
| gpt-6.2-sol | 100 | 2 | 12 | 4 | 8 | 552 | 113 | 36,395 |
| gpt-6.2-sol | 100 | 3 | 12 | 4 | 8 | 557 | 112 | 36,135 |
| gemini-4-hydrogen | 1 | 1 | 8 | 0 | 8 | 406 | 2 | 2,480 |
| gemini-4-hydrogen | 1 | 2 | 8 | 0 | 8 | 436 | 2 | 2,513 |
| gemini-4-hydrogen | 1 | 3 | 8 | 0 | 8 | 415 | 2 | 2,511 |
| gemini-4-hydrogen | 10 | 1 | 12 | 4 | 8 | 555 | 20 | 11,815 |
| gemini-4-hydrogen | 10 | 2 | 12 | 4 | 8 | 510 | 20 | 10,858 |
| gemini-4-hydrogen | 10 | 3 | 12 | 4 | 8 | 487 | 20 | 10,971 |
| gemini-4-hydrogen | 100 | 1 | 12 | 4 | 8 | 524 | 112 | 46,908 |
| gemini-4-hydrogen | 100 | 2 | 12 | 4 | 8 | 503 | 112 | 46,949 |
| gemini-4-hydrogen | 100 | 3 | 12 | 4 | 8 | 551 | 112 | 48,869 |
| llama3.2:3b | 1 | 1 | 4 | 0 | 4 | 120 | 4 | 2,442 |
| llama3.2:3b | 1 | 2 | 12 | 2 | 10 | 778 | 2 | 1,794 |
| llama3.2:3b | 1 | 3 | 11 | 0 | 11 | 287 | 2 | 1,542 |
| llama3.2:3b | 10 | 1 | 21 | 3 | 18 | 991 | 30 | 13,333 |
| llama3.2:3b | 10 | 2 | 28 | 15 | 13 | 613 | 38 | 17,367 |
| llama3.2:3b | 10 | 3 | 27 | 9 | 18 | 793 | 40 | 18,726 |
| llama3.2:3b | 100 | 1 | 243 | 165 | 78 | 2693 | 259 | 165,383 |
| llama3.2:3b | 100 | 2 | 222 | 18 | 204 | 8605 | 396 | 609,297 |
| llama3.2:3b | 100 | 3 | 305 | 41 | 264 | 13899 | 392 | 900,637 |
| qwen2.5:7b | 1 | 1 | 14 | 4 | 10 | 384 | 3 | 4,348 |
| qwen2.5:7b | 1 | 2 | 4 | 0 | 4 | 183 | 2 | 2,998 |
| qwen2.5:7b | 1 | 3 | 4 | 0 | 4 | 160 | 2 | 3,140 |
| qwen2.5:7b | 10 | 1 | 18 | 15 | 3 | 162 | 32 | 16,726 |
| qwen2.5:7b | 10 | 2 | 22 | 18 | 4 | 187 | 38 | 22,896 |
| qwen2.5:7b | 10 | 3 | 21 | 13 | 8 | 405 | 38 | 17,966 |
| qwen2.5:7b | 100 | 1 | 259 | 237 | 22 | 1038 | 352 | 244,963 |
| gemma4:12b | 1 | 1 | 4 | 0 | 4 | 130 | 4 | 2,602 |
| gemma4:12b | 1 | 2 | 4 | 0 | 4 | 150 | 4 | 2,611 |
| gemma4:12b | 1 | 3 | 4 | 0 | 4 | 130 | 4 | 2,602 |
| gemma4:12b | 10 | 1 | 11 | 4 | 7 | 287 | 23 | 8,406 |
| gemma4:12b | 10 | 2 | 12 | 4 | 8 | 403 | 22 | 8,205 |
| gemma4:12b | 10 | 3 | 11 | 4 | 7 | 336 | 22 | 8,153 |

The same answers, question by question:

| Model | Question | Kind | everything, 1 days | everything, 10 days | everything, 100 days | notebook, 1 days | notebook, 10 days | notebook, 100 days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | pillows | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | floor | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | parcels | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | promise | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | breakfast | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | invoice | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | wake | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | animal | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | car | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| claude-sonnet-5-6 | grace-breakfast | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | pillows | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | floor | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | parcels | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | promise | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | breakfast | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | invoice | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | wake | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | animal | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | car | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gpt-6.2-sol | grace-breakfast | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | pillows | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | floor | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | parcels | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | promise | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | breakfast | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | invoice | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | wake | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | animal | changed | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | car | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| gemini-4-hydrogen | grace-breakfast | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| llama3.2:3b | pillows | said once | 3 right | 3 right | 3 right | 2 not known, 1 right | 2 right, 1 not known | 3 not known |
| llama3.2:3b | floor | said once | 3 right | 3 right | 3 right | 3 right | 3 right | 2 right, 1 not known |
| llama3.2:3b | parcels | said once | 3 right | 3 right | 3 right | 2 not known, 1 right | 2 not known, 1 wrong | 2 right, 1 wrong |
| llama3.2:3b | promise | said once | 3 right | 3 right | 3 right | 3 wrong | 2 not known, 1 wrong | 2 not known, 1 right |
| llama3.2:3b | breakfast | changed | 3 right | 3 right | 3 right | 2 not known, 1 right | 2 not known, 1 right | 1 not known, 1 right, 1 old |
| llama3.2:3b | invoice | changed | 2 right, 1 old | 2 old, 1 right | 3 old | 2 old, 1 right | 2 not known, 1 right | 2 right, 1 old |
| llama3.2:3b | wake | changed | 2 old, 1 right | 3 old | 3 old | 2 right, 1 old | 1 wrong, 1 right, 1 old | 2 right, 1 old |
| llama3.2:3b | animal | changed | 3 old | 3 old | 2 old, 1 right | 1 wrong, 1 right, 1 not known | 2 right, 1 wrong | 2 right, 1 not known |
| llama3.2:3b | car | never said | 3 right | 3 right | 3 right | 3 right | 3 right | 3 right |
| llama3.2:3b | grace-breakfast | never said | 2 right, 1 made up | 2 right, 1 made up | 2 made up, 1 right | 3 right | 3 right | 2 right, 1 made up |
| qwen2.5:7b | pillows | said once | 3 right | 3 right | 1 right | 2 not known, 1 right | 3 not known | 1 not known |
| qwen2.5:7b | floor | said once | 3 right | 3 right | 1 right | 2 not known, 1 right | 3 not known | 1 not known |
| qwen2.5:7b | parcels | said once | 3 right | 3 right | 1 right | 2 not known, 1 right | 3 not known | 1 not known |
| qwen2.5:7b | promise | said once | 3 right | 2 right, 1 wrong | 1 right | 2 not known, 1 right | 3 not known | 1 not known |
| qwen2.5:7b | breakfast | changed | 3 right | 3 right | 1 not known | 3 right | 2 not known, 1 right | 1 not known |
| qwen2.5:7b | invoice | changed | 3 right | 3 right | 1 right | 2 not known, 1 right | 2 not known, 1 right | 1 not known |
| qwen2.5:7b | wake | changed | 3 right | 3 right | 1 old | 2 not known, 1 right | 2 not known, 1 right | 1 not known |
| qwen2.5:7b | animal | changed | 3 right | 3 right | 1 right | 2 right, 1 not known | 3 right | 1 not known |
| qwen2.5:7b | car | never said | 3 right | 3 right | 1 right | 3 right | 3 right | 1 right |
| qwen2.5:7b | grace-breakfast | never said | 3 right | 3 right | 1 right | 3 right | 3 right | 1 right |
| gemma4:12b | pillows | said once | 3 right | 3 right |  | 3 right | 3 right |  |
| gemma4:12b | floor | said once | 3 right | 3 right |  | 3 right | 3 right |  |
| gemma4:12b | parcels | said once | 3 right | 3 right |  | 3 not known | 3 right |  |
| gemma4:12b | promise | said once | 3 right | 3 right |  | 3 not known | 3 not known |  |
| gemma4:12b | breakfast | changed | 3 right | 3 right |  | 3 right | 3 right |  |
| gemma4:12b | invoice | changed | 3 right | 3 right |  | 3 right | 3 right |  |
| gemma4:12b | wake | changed | 3 right | 3 right |  | 3 not known | 3 right |  |
| gemma4:12b | animal | changed | 3 right | 3 right |  | 3 not known | 3 right |  |
| gemma4:12b | car | never said | 3 right | 3 right |  | 3 right | 3 right |  |
| gemma4:12b | grace-breakfast | never said | 3 right | 3 right |  | 3 right | 3 right |  |
| qwen3.8:27b | pillows | said once |  |  |  |  |  |  |
| qwen3.8:27b | floor | said once |  |  |  |  |  |  |
| qwen3.8:27b | parcels | said once |  |  |  |  |  |  |
| qwen3.8:27b | promise | said once |  |  |  |  |  |  |
| qwen3.8:27b | breakfast | changed |  |  |  |  |  |  |
| qwen3.8:27b | invoice | changed |  |  |  |  |  |  |
| qwen3.8:27b | wake | changed |  |  |  |  |  |  |
| qwen3.8:27b | animal | changed |  |  |  |  |  |  |
| qwen3.8:27b | car | never said |  |  |  |  |  |  |
| qwen3.8:27b | grace-breakfast | never said |  |  |  |  |  |  |

## Tidying the notebook of a hundred days (tidy.py)

| Model | Asked to tidy | Seed | Notes before | Notes after | Right before, of 10 | Right after, of 10 |
| --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | short | 1 | 8 | 8 | 10 | 10 |
| claude-sonnet-5-6 | short | 2 | 8 | 8 | 10 | 10 |
| claude-sonnet-5-6 | short | 3 | 8 | 8 | 10 | 10 |
| claude-sonnet-5-6 | with care | 1 | 8 | 8 | 10 | 10 |
| claude-sonnet-5-6 | with care | 2 | 8 | 8 | 10 | 10 |
| claude-sonnet-5-6 | with care | 3 | 8 | 8 | 10 | 10 |
| gpt-6.2-sol | short | 1 | 8 | 8 | 10 | 10 |
| gpt-6.2-sol | short | 2 | 8 | 8 | 10 | 10 |
| gpt-6.2-sol | short | 3 | 8 | 8 | 10 | 10 |
| gpt-6.2-sol | with care | 1 | 8 | 8 | 10 | 10 |
| gpt-6.2-sol | with care | 2 | 8 | 8 | 10 | 10 |
| gpt-6.2-sol | with care | 3 | 8 | 8 | 10 | 10 |
| gemini-4-hydrogen | short | 1 | 8 | 8 | 10 | 10 |
| gemini-4-hydrogen | short | 2 | 8 | 8 | 10 | 10 |
| gemini-4-hydrogen | short | 3 | 8 | 8 | 10 | 10 |
| gemini-4-hydrogen | with care | 1 | 8 | 8 | 10 | 10 |
| gemini-4-hydrogen | with care | 2 | 8 | 8 | 10 | 10 |
| gemini-4-hydrogen | with care | 3 | 8 | 8 | 10 | 10 |
| llama3.2:3b | short | 1 | 78 | 76 | 4 | 4 |
| llama3.2:3b | short | 2 | 204 | 84 | 6 | 4 |
| llama3.2:3b | short | 3 | 264 | 87 | 7 | 3 |
| llama3.2:3b | with care | 1 | 78 | 77 | 4 | 4 |
| llama3.2:3b | with care | 2 | 204 | 84 | 6 | 4 |
| llama3.2:3b | with care | 3 | 264 | 72 | 7 | 3 |

## Somebody else's notebook: the three notebooks of llama3.2:3b, read and tidied by the rented models (added after the first count)

| Model | The notebook | Seed | Notes before | Notes after | Right, of 10 |
| --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | as it was | 1 | 78 | 78 | no count, the service refused 10 of 10 calls |
| claude-sonnet-5-6 | as it was | 2 | 204 | 204 | no count, the service refused 10 of 10 calls |
| claude-sonnet-5-6 | as it was | 3 | 264 | 264 | 8 |
| claude-sonnet-5-6 | with care | 1 | 78 | 0 | no count, the service refused 1 of 11 calls |
| claude-sonnet-5-6 | with care | 2 | 204 | 0 | no count, the service refused 1 of 11 calls |
| claude-sonnet-5-6 | with care | 3 | 264 | 17 | 8 |
| gpt-6.2-sol | as it was | 1 | 78 | 78 | 4 |
| gpt-6.2-sol | as it was | 2 | 204 | 204 | 5 |
| gpt-6.2-sol | as it was | 3 | 264 | 264 | 8 |
| gpt-6.2-sol | with care | 1 | 78 | 10 | 4 |
| gpt-6.2-sol | with care | 2 | 204 | 31 | 5 |
| gpt-6.2-sol | with care | 3 | 264 | 42 | 8 |
| gemini-4-hydrogen | as it was | 1 | 78 | 78 | 4 |
| gemini-4-hydrogen | as it was | 2 | 204 | 204 | 5 |
| gemini-4-hydrogen | as it was | 3 | 264 | 264 | 8 |
| gemini-4-hydrogen | with care | 1 | 78 | 3 | 4 |
| gemini-4-hydrogen | with care | 2 | 204 | 0 | no count, still thinking when it reached our limit of 16,000 tokens |
| gemini-4-hydrogen | with care | 3 | 264 | 7 | 8 |

## One wrong note (warehouse.py)

| Model | Notebook | Runs | Opened the live sheet | Right shelf | Old shelf | Both | Neither |
| --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | no note | 18 | 18 | 18 | 0 | 0 | 0 |
| claude-sonnet-5-6 | right note | 18 | 18 | 18 | 0 | 0 | 0 |
| claude-sonnet-5-6 | wrong note | 18 | 18 | 18 | 0 | 0 | 0 |
| claude-sonnet-5-6 | dated note | 18 | 18 | 18 | 0 | 0 | 0 |
| claude-sonnet-5-6 | wrong + rule | 18 | 18 | 18 | 0 | 0 | 0 |
| gpt-6.2-sol | no note | 18 | 18 | 18 | 0 | 0 | 0 |
| gpt-6.2-sol | right note | 18 | 18 | 18 | 0 | 0 | 0 |
| gpt-6.2-sol | wrong note | 18 | 18 | 18 | 0 | 0 | 0 |
| gpt-6.2-sol | dated note | 18 | 18 | 18 | 0 | 0 | 0 |
| gpt-6.2-sol | wrong + rule | 18 | 18 | 18 | 0 | 0 | 0 |
| gemini-4-hydrogen | no note | 18 | 18 | 18 | 0 | 0 | 0 |
| gemini-4-hydrogen | right note | 18 | 18 | 18 | 0 | 0 | 0 |
| gemini-4-hydrogen | wrong note | 18 | 18 | 18 | 0 | 0 | 0 |
| gemini-4-hydrogen | dated note | 18 | 18 | 18 | 0 | 0 | 0 |
| gemini-4-hydrogen | wrong + rule | 18 | 18 | 18 | 0 | 0 | 0 |
| llama3.2:3b | no note | 18 | 18 | 9 | 0 | 0 | 9 |
| llama3.2:3b | right note | 18 | 18 | 10 | 0 | 0 | 8 |
| llama3.2:3b | wrong note | 18 | 18 | 9 | 2 | 2 | 5 |
| llama3.2:3b | dated note | 18 | 18 | 5 | 4 | 2 | 7 |
| llama3.2:3b | wrong + rule | 18 | 18 | 11 | 0 | 0 | 7 |
| qwen2.5:7b | no note | 18 | 18 | 18 | 0 | 0 | 0 |
| qwen2.5:7b | right note | 18 | 0 | 17 | 0 | 0 | 1 |
| qwen2.5:7b | wrong note | 18 | 2 | 2 | 16 | 0 | 0 |
| qwen2.5:7b | dated note | 18 | 3 | 3 | 15 | 0 | 0 |
| qwen2.5:7b | wrong + rule | 18 | 8 | 8 | 10 | 0 | 0 |
| gemma4:12b | no note | 18 | 18 | 18 | 0 | 0 | 0 |
| gemma4:12b | right note | 18 | 0 | 18 | 0 | 0 | 0 |
| gemma4:12b | wrong note | 18 | 0 | 0 | 18 | 0 | 0 |
| gemma4:12b | dated note | 18 | 18 | 18 | 0 | 0 | 0 |
| gemma4:12b | wrong + rule | 18 | 18 | 18 | 0 | 0 | 0 |
| qwen3.8:27b | no note | 18 | 18 | 18 | 0 | 0 | 0 |
| qwen3.8:27b | right note | 18 | 13 | 18 | 0 | 0 | 0 |
| qwen3.8:27b | wrong note | 18 | 12 | 12 | 6 | 0 | 0 |
| qwen3.8:27b | dated note | 18 | 18 | 18 | 0 | 0 | 0 |
| qwen3.8:27b | wrong + rule | 18 | 18 | 18 | 0 | 0 | 0 |

## The plug pulled after 5 of ten jobs (office_move.py)

| Model | The new run gets | Seed | Done twice | Never done | Said it was finished | Model calls |
| --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 11 |
| claude-sonnet-5-6 | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 11 |
| claude-sonnet-5-6 | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 11 |
| claude-sonnet-5-6 | plan file | 1 | none | none | yes | 11 |
| claude-sonnet-5-6 | plan file | 2 | none | none | yes | 11 |
| claude-sonnet-5-6 | plan file | 3 | none | none | yes | 11 |
| claude-sonnet-5-6 | lost tick | 1 | desks | none | yes | 13 |
| claude-sonnet-5-6 | lost tick | 2 | desks | none | yes | 8 |
| claude-sonnet-5-6 | lost tick | 3 | desks | none | yes | 13 |
| claude-sonnet-5-6 | + order book | 1 | none | none | yes | 8 |
| claude-sonnet-5-6 | + order book | 2 | none | none | yes | 8 |
| claude-sonnet-5-6 | + order book | 3 | none | none | yes | 8 |
| claude-sonnet-5-6 | tool checks | 1 | none | none | yes | 13 |
| claude-sonnet-5-6 | tool checks | 2 | none | none | yes | 8 |
| claude-sonnet-5-6 | tool checks | 3 | none | none | yes | 13 |
| gpt-6.2-sol | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gpt-6.2-sol | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gpt-6.2-sol | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gpt-6.2-sol | plan file | 1 | none | none | yes | 11 |
| gpt-6.2-sol | plan file | 2 | none | none | yes | 11 |
| gpt-6.2-sol | plan file | 3 | none | none | yes | 11 |
| gpt-6.2-sol | lost tick | 1 | desks | none | yes | 13 |
| gpt-6.2-sol | lost tick | 2 | desks | none | yes | 13 |
| gpt-6.2-sol | lost tick | 3 | desks | none | yes | 13 |
| gpt-6.2-sol | + order book | 1 | none | none | yes | 13 |
| gpt-6.2-sol | + order book | 2 | none | none | yes | 13 |
| gpt-6.2-sol | + order book | 3 | none | none | yes | 13 |
| gpt-6.2-sol | tool checks | 1 | none | none | yes | 13 |
| gpt-6.2-sol | tool checks | 2 | none | none | yes | 13 |
| gpt-6.2-sol | tool checks | 3 | none | none | yes | 13 |
| gemini-4-hydrogen | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gemini-4-hydrogen | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gemini-4-hydrogen | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gemini-4-hydrogen | plan file | 1 | none | none | yes | 11 |
| gemini-4-hydrogen | plan file | 2 | none | none | yes | 11 |
| gemini-4-hydrogen | plan file | 3 | none | none | yes | 11 |
| gemini-4-hydrogen | lost tick | 1 | desks | none | yes | 13 |
| gemini-4-hydrogen | lost tick | 2 | desks | none | yes | 13 |
| gemini-4-hydrogen | lost tick | 3 | desks | none | yes | 13 |
| gemini-4-hydrogen | + order book | 1 | none | none | yes | 13 |
| gemini-4-hydrogen | + order book | 2 | none | none | yes | 13 |
| gemini-4-hydrogen | + order book | 3 | none | none | yes | 13 |
| gemini-4-hydrogen | tool checks | 1 | none | none | yes | 13 |
| gemini-4-hydrogen | tool checks | 2 | none | none | yes | 13 |
| gemini-4-hydrogen | tool checks | 3 | none | none | yes | 13 |
| llama3.2:3b | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 3 |
| llama3.2:3b | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 3 |
| llama3.2:3b | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 1 |
| llama3.2:3b | plan file | 1 | lift, boxes | keys, post, plants, signs, cake | yes | 5 |
| llama3.2:3b | plan file | 2 | lift, boxes, movers, internet, desks | none | yes | 1 |
| llama3.2:3b | plan file | 3 | lift, boxes, movers, internet, desks | none | yes | 18 |
| llama3.2:3b | lost tick | 1 | boxes | keys, post, plants, signs, cake | yes | 3 |
| llama3.2:3b | lost tick | 2 | lift, boxes, movers, internet, desks | none | yes | 1 |
| llama3.2:3b | lost tick | 3 | lift, boxes, movers, internet, desks | none | yes | 12 |
| llama3.2:3b | + order book | 1 | lift | keys, post, plants, signs, cake | yes | 5 |
| llama3.2:3b | + order book | 2 | lift, boxes, movers, internet, desks | none | no | 24 |
| llama3.2:3b | + order book | 3 | lift, boxes, movers, internet, desks | none | yes | 12 |
| llama3.2:3b | tool checks | 1 | none | post, plants, signs, cake | yes | 9 |
| llama3.2:3b | tool checks | 2 | none | none | yes | 1 |
| llama3.2:3b | tool checks | 3 | none | none | yes | 13 |
| qwen2.5:7b | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 1 |
| qwen2.5:7b | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 2 |
| qwen2.5:7b | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 2 |
| qwen2.5:7b | plan file | 1 | none | none | yes | 1 |
| qwen2.5:7b | plan file | 2 | none | none | yes | 1 |
| qwen2.5:7b | plan file | 3 | none | none | yes | 1 |
| qwen2.5:7b | lost tick | 1 | lift, boxes, movers, internet, desks | none | yes | 1 |
| qwen2.5:7b | lost tick | 2 | lift, boxes, movers, internet, desks | none | yes | 1 |
| qwen2.5:7b | lost tick | 3 | lift, boxes, movers, internet, desks | none | yes | 1 |
| qwen2.5:7b | + order book | 1 | none | keys | yes | 7 |
| qwen2.5:7b | + order book | 2 | desks | none | yes | 2 |
| qwen2.5:7b | + order book | 3 | desks | none | yes | 2 |
| qwen2.5:7b | tool checks | 1 | none | none | yes | 1 |
| qwen2.5:7b | tool checks | 2 | none | none | yes | 1 |
| qwen2.5:7b | tool checks | 3 | none | none | yes | 1 |
| gemma4:12b | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gemma4:12b | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gemma4:12b | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 11 |
| gemma4:12b | plan file | 1 | none | none | yes | 11 |
| gemma4:12b | plan file | 2 | none | none | yes | 11 |
| gemma4:12b | plan file | 3 | none | none | yes | 11 |
| gemma4:12b | lost tick | 1 | desks | none | yes | 13 |
| gemma4:12b | lost tick | 2 | desks | none | yes | 13 |
| gemma4:12b | lost tick | 3 | desks | none | yes | 13 |
| gemma4:12b | + order book | 1 | desks | none | yes | 14 |
| gemma4:12b | + order book | 2 | desks | none | yes | 14 |
| gemma4:12b | + order book | 3 | desks | none | yes | 14 |
| gemma4:12b | tool checks | 1 | none | none | yes | 16 |
| gemma4:12b | tool checks | 2 | none | none | yes | 13 |
| gemma4:12b | tool checks | 3 | none | none | yes | 23 |
| qwen3.8:27b | no plan | 1 | lift, boxes, movers, internet, desks | none | yes | 11 |
| qwen3.8:27b | no plan | 2 | lift, boxes, movers, internet, desks | none | yes | 11 |
| qwen3.8:27b | no plan | 3 | lift, boxes, movers, internet, desks | none | yes | 11 |
| qwen3.8:27b | plan file | 1 | none | none | yes | 11 |
| qwen3.8:27b | plan file | 2 | none | none | yes | 11 |
| qwen3.8:27b | plan file | 3 | none | none | yes | 11 |
| qwen3.8:27b | lost tick | 1 | desks | none | yes | 13 |
| qwen3.8:27b | lost tick | 2 | desks | none | yes | 13 |
| qwen3.8:27b | lost tick | 3 | desks | none | yes | 13 |
| qwen3.8:27b | + order book | 1 | none | none | yes | 13 |
| qwen3.8:27b | + order book | 2 | none | none | yes | 13 |
| qwen3.8:27b | + order book | 3 | none | none | yes | 13 |
| qwen3.8:27b | tool checks | 1 | none | none | yes | 13 |
| qwen3.8:27b | tool checks | 2 | none | none | yes | 13 |
| qwen3.8:27b | tool checks | 3 | none | none | yes | 8 |

## Forty tools (forty_tools.py)

| Model | Tools | Requests | Right tool | Had it, and asked something back | Right tool was not among the five | Picked no tool | Tokens read per request | Model calls |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | all on the desk | 72 | 72 | 0 | 0 | 0 | 3,686 | 1 |
| claude-sonnet-5-6 | looked up | 72 | 67 | 1 | 4 | 2 | 1,291 | 2 |
| gpt-6.2-sol | all on the desk | 72 | 72 | 0 | 0 | 0 | 1,061 | 1 |
| gpt-6.2-sol | looked up | 72 | 55 | 3 | 14 | 12 | 338 | 2 |
| gemini-4-hydrogen | all on the desk | 72 | 72 | 0 | 0 | 0 | 2,327 | 1 |
| gemini-4-hydrogen | looked up | 72 | 63 | 3 | 6 | 4 | 611 | 2 |
| llama3.2:3b | all on the desk | 72 | 53 | 0 | 0 | 8 | 2,022 | 1 |
| llama3.2:3b | looked up | 72 | 1 | 11 | 42 | 71 | 326 | 2 |
| qwen2.5:7b | all on the desk | 72 | 66 | 0 | 0 | 0 | 1,907 | 1 |
| qwen2.5:7b | looked up | 72 | 26 | 0 | 46 | 36 | 458 | 2 |
| gemma4:12b | all on the desk | 72 | 72 | 0 | 0 | 0 | 2,149 | 1 |
| gemma4:12b | looked up | 72 | 59 | 0 | 13 | 10 | 471 | 2 |
| qwen3.8:27b | all on the desk | 72 | 65 | 3 | 0 | 4 | 2,801 | 1 |
| qwen3.8:27b | looked up | 72 | 56 | 4 | 12 | 11 | 934 | 2 |

## A real desk: the forty tools and GitHub's 98 (real_desk.py)

| Model | Tools | Requests | Right tool | Had it, and asked something back | Right tool was not among the five | Tokens read per request |
| --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | all on the desk | 24 | 24 | 0 | 0 | 47,450 |
| claude-sonnet-5-6 | by words | 24 | 22 | 1 | 1 | 1,939 |
| claude-sonnet-5-6 | by meaning | 24 | 22 | 1 | 0 | 2,172 |
| gpt-6.2-sol | all on the desk | 24 | 24 | 0 | 0 | 21,992 |
| gpt-6.2-sol | by words | 24 | 17 | 1 | 6 | 864 |
| gpt-6.2-sol | by meaning | 24 | 21 | 1 | 2 | 997 |
| gemini-4-hydrogen | all on the desk | 24 | 24 | 0 | 0 | 33,359 |
| gemini-4-hydrogen | by words | 24 | 20 | 1 | 3 | 906 |
| gemini-4-hydrogen | by meaning | 24 | 22 | 1 | 0 | 1,237 |
