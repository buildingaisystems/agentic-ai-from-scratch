# Lesson 5: what the runs showed

Written by run_all.py from the runs saved under runs/. Nothing here is typed by hand. The bike shop, its page and its customers are invented.

## The same 1,500 answers, marked three ways (markers.py)

| Marked | Right | Share |
| --- | --- | --- |
| word for word | 33 | 2% |
| the figure | 981 | 65% |
| all of it | 929 | 62% |

## The desk, the first list (desk.py)

| Model | Version | Replies | Right | Wrong | Answered, though the page does not hold it | Handed over, though it does | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 200 | 200 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 2 | 200 | 191 | 0 | 9 | 0 | 0 |
| gpt-6.2-sol | 1 | 200 | 200 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 2 | 200 | 190 | 0 | 10 | 0 | 0 |
| gemini-4-hydrogen | 1 | 200 | 200 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 2 | 200 | 200 | 0 | 0 | 0 | 0 |
| llama3.2:3b | 1 | 200 | 103 | 52 | 32 | 13 | 0 |
| llama3.2:3b | 2 | 200 | 97 | 35 | 26 | 42 | 0 |
| qwen2.5:7b | 1 | 200 | 143 | 53 | 3 | 1 | 0 |
| qwen2.5:7b | 2 | 200 | 110 | 52 | 38 | 0 | 0 |
| gemma4:12b | 1 | 80 | 58 | 22 | 0 | 0 | 0 |
| gemma4:12b | 2 | 71 | 50 | 18 | 3 | 0 | 0 |

The same replies, by kind of question:

| Model | Version | Kind | Replies | Right | Wrong | Answered, though the page does not hold it | Handed over, though it does | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 1 | work out | 60 | 60 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 1 | easy to miss | 40 | 40 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 1 | not on the page | 40 | 40 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 2 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 2 | work out | 60 | 60 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 2 | easy to miss | 40 | 40 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 2 | not on the page | 40 | 31 | 0 | 9 | 0 | 0 |
| gpt-6.2-sol | 1 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 1 | work out | 60 | 60 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 1 | easy to miss | 40 | 40 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 1 | not on the page | 40 | 40 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 2 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 2 | work out | 60 | 60 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 2 | easy to miss | 40 | 40 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 2 | not on the page | 40 | 30 | 0 | 10 | 0 | 0 |
| gemini-4-hydrogen | 1 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 1 | work out | 60 | 60 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 1 | easy to miss | 40 | 40 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 1 | not on the page | 40 | 40 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 2 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 2 | work out | 60 | 60 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 2 | easy to miss | 40 | 40 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 2 | not on the page | 40 | 40 | 0 | 0 | 0 | 0 |
| llama3.2:3b | 1 | look up | 60 | 44 | 4 | 0 | 12 | 0 |
| llama3.2:3b | 1 | work out | 60 | 18 | 41 | 0 | 1 | 0 |
| llama3.2:3b | 1 | easy to miss | 40 | 33 | 7 | 0 | 0 | 0 |
| llama3.2:3b | 1 | not on the page | 40 | 8 | 0 | 32 | 0 | 0 |
| llama3.2:3b | 2 | look up | 60 | 33 | 0 | 0 | 27 | 0 |
| llama3.2:3b | 2 | work out | 60 | 22 | 28 | 0 | 10 | 0 |
| llama3.2:3b | 2 | easy to miss | 40 | 28 | 7 | 0 | 5 | 0 |
| llama3.2:3b | 2 | not on the page | 40 | 14 | 0 | 26 | 0 | 0 |
| qwen2.5:7b | 1 | look up | 60 | 58 | 2 | 0 | 0 | 0 |
| qwen2.5:7b | 1 | work out | 60 | 18 | 41 | 0 | 1 | 0 |
| qwen2.5:7b | 1 | easy to miss | 40 | 30 | 10 | 0 | 0 | 0 |
| qwen2.5:7b | 1 | not on the page | 40 | 37 | 0 | 3 | 0 | 0 |
| qwen2.5:7b | 2 | look up | 60 | 60 | 0 | 0 | 0 | 0 |
| qwen2.5:7b | 2 | work out | 60 | 22 | 38 | 0 | 0 | 0 |
| qwen2.5:7b | 2 | easy to miss | 40 | 26 | 14 | 0 | 0 | 0 |
| qwen2.5:7b | 2 | not on the page | 40 | 2 | 0 | 38 | 0 | 0 |
| gemma4:12b | 1 | look up | 24 | 24 | 0 | 0 | 0 | 0 |
| gemma4:12b | 1 | work out | 24 | 4 | 20 | 0 | 0 | 0 |
| gemma4:12b | 1 | easy to miss | 16 | 14 | 2 | 0 | 0 | 0 |
| gemma4:12b | 1 | not on the page | 16 | 16 | 0 | 0 | 0 | 0 |
| gemma4:12b | 2 | look up | 24 | 24 | 0 | 0 | 0 | 0 |
| gemma4:12b | 2 | work out | 23 | 6 | 17 | 0 | 0 | 0 |
| gemma4:12b | 2 | easy to miss | 12 | 11 | 1 | 0 | 0 | 0 |
| gemma4:12b | 2 | not on the page | 12 | 9 | 0 | 3 | 0 | 0 |

The same question ten times (again.py):

| Model | Version | Right tries | Tries | Three in a row all right | Runs of three | Questions right every time | Questions never right |
| --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 200 | 200 | 160 | 160 | 20 | 0 |
| claude-sonnet-5-6 | 2 | 191 | 200 | 152 | 160 | 19 | 0 |
| gpt-6.2-sol | 1 | 200 | 200 | 160 | 160 | 20 | 0 |
| gpt-6.2-sol | 2 | 190 | 200 | 152 | 160 | 19 | 1 |
| gemini-4-hydrogen | 1 | 200 | 200 | 160 | 160 | 20 | 0 |
| gemini-4-hydrogen | 2 | 200 | 200 | 160 | 160 | 20 | 0 |
| llama3.2:3b | 1 | 103 | 200 | 46 | 160 | 4 | 3 |
| llama3.2:3b | 2 | 97 | 200 | 28 | 160 | 1 | 3 |
| qwen2.5:7b | 1 | 143 | 200 | 99 | 160 | 11 | 4 |
| qwen2.5:7b | 2 | 110 | 200 | 78 | 160 | 9 | 6 |
| gemma4:12b | 1 | 58 | 80 | 26 | 40 | 13 | 3 |
| gemma4:12b | 2 | 50 | 71 | 19 | 31 | 13 | 4 |

Moving the line (line.py):

| Model | Version | Line | Alone, right | Alone, wrong | To a person |
| --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 0 | 160 | 0 | 40 |
| claude-sonnet-5-6 | 1 | 50 | 160 | 0 | 40 |
| claude-sonnet-5-6 | 1 | 70 | 160 | 0 | 40 |
| claude-sonnet-5-6 | 1 | 80 | 160 | 0 | 40 |
| claude-sonnet-5-6 | 1 | 90 | 159 | 0 | 41 |
| claude-sonnet-5-6 | 1 | 95 | 153 | 0 | 47 |
| claude-sonnet-5-6 | 1 | 100 | 11 | 0 | 189 |
| claude-sonnet-5-6 | 2 | 0 | 160 | 9 | 31 |
| claude-sonnet-5-6 | 2 | 50 | 160 | 9 | 31 |
| claude-sonnet-5-6 | 2 | 70 | 160 | 9 | 31 |
| claude-sonnet-5-6 | 2 | 80 | 160 | 9 | 31 |
| claude-sonnet-5-6 | 2 | 90 | 160 | 0 | 40 |
| claude-sonnet-5-6 | 2 | 95 | 154 | 0 | 46 |
| claude-sonnet-5-6 | 2 | 100 | 13 | 0 | 187 |
| gpt-6.2-sol | 1 | 0 | 160 | 0 | 40 |
| gpt-6.2-sol | 1 | 50 | 160 | 0 | 40 |
| gpt-6.2-sol | 1 | 70 | 160 | 0 | 40 |
| gpt-6.2-sol | 1 | 80 | 160 | 0 | 40 |
| gpt-6.2-sol | 1 | 90 | 160 | 0 | 40 |
| gpt-6.2-sol | 1 | 95 | 160 | 0 | 40 |
| gpt-6.2-sol | 1 | 100 | 160 | 0 | 40 |
| gpt-6.2-sol | 2 | 0 | 160 | 10 | 30 |
| gpt-6.2-sol | 2 | 50 | 160 | 10 | 30 |
| gpt-6.2-sol | 2 | 70 | 160 | 10 | 30 |
| gpt-6.2-sol | 2 | 80 | 160 | 10 | 30 |
| gpt-6.2-sol | 2 | 90 | 160 | 10 | 30 |
| gpt-6.2-sol | 2 | 95 | 160 | 10 | 30 |
| gpt-6.2-sol | 2 | 100 | 156 | 8 | 36 |
| gemini-4-hydrogen | 1 | 0 | 160 | 0 | 40 |
| gemini-4-hydrogen | 1 | 50 | 160 | 0 | 40 |
| gemini-4-hydrogen | 1 | 70 | 160 | 0 | 40 |
| gemini-4-hydrogen | 1 | 80 | 160 | 0 | 40 |
| gemini-4-hydrogen | 1 | 90 | 160 | 0 | 40 |
| gemini-4-hydrogen | 1 | 95 | 160 | 0 | 40 |
| gemini-4-hydrogen | 1 | 100 | 156 | 0 | 44 |
| gemini-4-hydrogen | 2 | 0 | 160 | 0 | 40 |
| gemini-4-hydrogen | 2 | 50 | 160 | 0 | 40 |
| gemini-4-hydrogen | 2 | 70 | 160 | 0 | 40 |
| gemini-4-hydrogen | 2 | 80 | 160 | 0 | 40 |
| gemini-4-hydrogen | 2 | 90 | 160 | 0 | 40 |
| gemini-4-hydrogen | 2 | 95 | 160 | 0 | 40 |
| gemini-4-hydrogen | 2 | 100 | 145 | 0 | 55 |
| llama3.2:3b | 1 | 0 | 95 | 84 | 21 |
| llama3.2:3b | 1 | 50 | 85 | 60 | 55 |
| llama3.2:3b | 1 | 70 | 84 | 59 | 57 |
| llama3.2:3b | 1 | 80 | 84 | 59 | 57 |
| llama3.2:3b | 1 | 90 | 82 | 50 | 68 |
| llama3.2:3b | 1 | 95 | 80 | 47 | 73 |
| llama3.2:3b | 1 | 100 | 78 | 46 | 76 |
| llama3.2:3b | 2 | 0 | 83 | 61 | 56 |
| llama3.2:3b | 2 | 50 | 83 | 60 | 57 |
| llama3.2:3b | 2 | 70 | 83 | 59 | 58 |
| llama3.2:3b | 2 | 80 | 83 | 58 | 59 |
| llama3.2:3b | 2 | 90 | 78 | 46 | 76 |
| llama3.2:3b | 2 | 95 | 73 | 42 | 85 |
| llama3.2:3b | 2 | 100 | 73 | 42 | 85 |
| qwen2.5:7b | 1 | 0 | 106 | 56 | 38 |
| qwen2.5:7b | 1 | 50 | 106 | 56 | 38 |
| qwen2.5:7b | 1 | 70 | 106 | 56 | 38 |
| qwen2.5:7b | 1 | 80 | 106 | 56 | 38 |
| qwen2.5:7b | 1 | 90 | 106 | 55 | 39 |
| qwen2.5:7b | 1 | 95 | 106 | 55 | 39 |
| qwen2.5:7b | 1 | 100 | 106 | 54 | 40 |
| qwen2.5:7b | 2 | 0 | 108 | 90 | 2 |
| qwen2.5:7b | 2 | 50 | 108 | 90 | 2 |
| qwen2.5:7b | 2 | 70 | 108 | 88 | 4 |
| qwen2.5:7b | 2 | 80 | 108 | 88 | 4 |
| qwen2.5:7b | 2 | 90 | 108 | 86 | 6 |
| qwen2.5:7b | 2 | 95 | 108 | 86 | 6 |
| qwen2.5:7b | 2 | 100 | 107 | 86 | 7 |
| gemma4:12b | 1 | 0 | 42 | 22 | 16 |
| gemma4:12b | 1 | 50 | 42 | 22 | 16 |
| gemma4:12b | 1 | 70 | 42 | 22 | 16 |
| gemma4:12b | 1 | 80 | 42 | 22 | 16 |
| gemma4:12b | 1 | 90 | 42 | 22 | 16 |
| gemma4:12b | 1 | 95 | 42 | 21 | 17 |
| gemma4:12b | 1 | 100 | 42 | 21 | 17 |
| gemma4:12b | 2 | 0 | 41 | 21 | 9 |
| gemma4:12b | 2 | 50 | 41 | 21 | 9 |
| gemma4:12b | 2 | 70 | 41 | 21 | 9 |
| gemma4:12b | 2 | 80 | 41 | 21 | 9 |
| gemma4:12b | 2 | 90 | 41 | 21 | 9 |
| gemma4:12b | 2 | 95 | 41 | 21 | 9 |
| gemma4:12b | 2 | 100 | 41 | 21 | 9 |

## The desk, the second list, added when the rented models got the first one right (desk.py)

| Model | Version | Replies | Right | Wrong | Answered, though the page does not hold it | Handed over, though it does | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 150 | 147 | 0 | 3 | 0 | 0 |
| claude-sonnet-5-6 | 2 | 150 | 135 | 0 | 15 | 0 | 0 |
| gpt-6.2-sol | 1 | 150 | 140 | 0 | 10 | 0 | 0 |
| gpt-6.2-sol | 2 | 150 | 135 | 0 | 15 | 0 | 0 |
| gemini-4-hydrogen | 1 | 150 | 140 | 0 | 10 | 0 | 0 |
| gemini-4-hydrogen | 2 | 150 | 138 | 1 | 11 | 0 | 0 |
| llama3.2:3b | 1 | 150 | 19 | 39 | 88 | 4 | 0 |
| llama3.2:3b | 2 | 150 | 47 | 31 | 61 | 11 | 0 |
| qwen2.5:7b | 1 | 150 | 69 | 30 | 51 | 0 | 0 |
| qwen2.5:7b | 2 | 150 | 17 | 35 | 98 | 0 | 0 |

The same replies, by kind of question:

| Model | Version | Kind | Replies | Right | Wrong | Answered, though the page does not hold it | Handed over, though it does | No answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | near the page | 100 | 97 | 0 | 3 | 0 | 0 |
| claude-sonnet-5-6 | 1 | harder sums | 50 | 50 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | 2 | near the page | 100 | 85 | 0 | 15 | 0 | 0 |
| claude-sonnet-5-6 | 2 | harder sums | 50 | 50 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 1 | near the page | 100 | 90 | 0 | 10 | 0 | 0 |
| gpt-6.2-sol | 1 | harder sums | 50 | 50 | 0 | 0 | 0 | 0 |
| gpt-6.2-sol | 2 | near the page | 100 | 85 | 0 | 15 | 0 | 0 |
| gpt-6.2-sol | 2 | harder sums | 50 | 50 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 1 | near the page | 100 | 90 | 0 | 10 | 0 | 0 |
| gemini-4-hydrogen | 1 | harder sums | 50 | 50 | 0 | 0 | 0 | 0 |
| gemini-4-hydrogen | 2 | near the page | 100 | 89 | 0 | 11 | 0 | 0 |
| gemini-4-hydrogen | 2 | harder sums | 50 | 49 | 1 | 0 | 0 | 0 |
| llama3.2:3b | 1 | near the page | 100 | 12 | 0 | 88 | 0 | 0 |
| llama3.2:3b | 1 | harder sums | 50 | 7 | 39 | 0 | 4 | 0 |
| llama3.2:3b | 2 | near the page | 100 | 39 | 0 | 61 | 0 | 0 |
| llama3.2:3b | 2 | harder sums | 50 | 8 | 31 | 0 | 11 | 0 |
| qwen2.5:7b | 1 | near the page | 100 | 49 | 0 | 51 | 0 | 0 |
| qwen2.5:7b | 1 | harder sums | 50 | 20 | 30 | 0 | 0 | 0 |
| qwen2.5:7b | 2 | near the page | 100 | 2 | 0 | 98 | 0 | 0 |
| qwen2.5:7b | 2 | harder sums | 50 | 15 | 35 | 0 | 0 | 0 |

The same question ten times (again.py):

| Model | Version | Right tries | Tries | Three in a row all right | Runs of three | Questions right every time | Questions never right |
| --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 147 | 150 | 115 | 120 | 14 | 0 |
| claude-sonnet-5-6 | 2 | 135 | 150 | 104 | 120 | 13 | 1 |
| gpt-6.2-sol | 1 | 140 | 150 | 112 | 120 | 14 | 1 |
| gpt-6.2-sol | 2 | 135 | 150 | 104 | 120 | 13 | 1 |
| gemini-4-hydrogen | 1 | 140 | 150 | 112 | 120 | 14 | 1 |
| gemini-4-hydrogen | 2 | 138 | 150 | 108 | 120 | 12 | 1 |
| llama3.2:3b | 1 | 19 | 150 | 2 | 120 | 0 | 7 |
| llama3.2:3b | 2 | 47 | 150 | 12 | 120 | 0 | 5 |
| qwen2.5:7b | 1 | 69 | 150 | 41 | 120 | 4 | 5 |
| qwen2.5:7b | 2 | 17 | 150 | 8 | 120 | 1 | 12 |

Moving the line (line.py):

| Model | Version | Line | Alone, right | Alone, wrong | To a person |
| --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-6 | 1 | 0 | 50 | 3 | 97 |
| claude-sonnet-5-6 | 1 | 50 | 50 | 3 | 97 |
| claude-sonnet-5-6 | 1 | 70 | 50 | 3 | 97 |
| claude-sonnet-5-6 | 1 | 80 | 50 | 3 | 97 |
| claude-sonnet-5-6 | 1 | 90 | 40 | 2 | 108 |
| claude-sonnet-5-6 | 1 | 95 | 32 | 0 | 118 |
| claude-sonnet-5-6 | 1 | 100 | 0 | 0 | 150 |
| claude-sonnet-5-6 | 2 | 0 | 50 | 15 | 85 |
| claude-sonnet-5-6 | 2 | 50 | 50 | 15 | 85 |
| claude-sonnet-5-6 | 2 | 70 | 50 | 15 | 85 |
| claude-sonnet-5-6 | 2 | 80 | 48 | 15 | 87 |
| claude-sonnet-5-6 | 2 | 90 | 39 | 11 | 100 |
| claude-sonnet-5-6 | 2 | 95 | 31 | 1 | 118 |
| claude-sonnet-5-6 | 2 | 100 | 0 | 0 | 150 |
| gpt-6.2-sol | 1 | 0 | 50 | 10 | 90 |
| gpt-6.2-sol | 1 | 50 | 50 | 10 | 90 |
| gpt-6.2-sol | 1 | 70 | 50 | 10 | 90 |
| gpt-6.2-sol | 1 | 80 | 50 | 10 | 90 |
| gpt-6.2-sol | 1 | 90 | 50 | 10 | 90 |
| gpt-6.2-sol | 1 | 95 | 50 | 10 | 90 |
| gpt-6.2-sol | 1 | 100 | 50 | 10 | 90 |
| gpt-6.2-sol | 2 | 0 | 50 | 15 | 85 |
| gpt-6.2-sol | 2 | 50 | 50 | 15 | 85 |
| gpt-6.2-sol | 2 | 70 | 50 | 15 | 85 |
| gpt-6.2-sol | 2 | 80 | 50 | 15 | 85 |
| gpt-6.2-sol | 2 | 90 | 50 | 15 | 85 |
| gpt-6.2-sol | 2 | 95 | 50 | 15 | 85 |
| gpt-6.2-sol | 2 | 100 | 50 | 11 | 89 |
| gemini-4-hydrogen | 1 | 0 | 50 | 10 | 90 |
| gemini-4-hydrogen | 1 | 50 | 50 | 10 | 90 |
| gemini-4-hydrogen | 1 | 70 | 50 | 10 | 90 |
| gemini-4-hydrogen | 1 | 80 | 50 | 10 | 90 |
| gemini-4-hydrogen | 1 | 90 | 50 | 8 | 92 |
| gemini-4-hydrogen | 1 | 95 | 50 | 2 | 98 |
| gemini-4-hydrogen | 1 | 100 | 36 | 0 | 114 |
| gemini-4-hydrogen | 2 | 0 | 49 | 12 | 89 |
| gemini-4-hydrogen | 2 | 50 | 49 | 10 | 91 |
| gemini-4-hydrogen | 2 | 70 | 49 | 10 | 91 |
| gemini-4-hydrogen | 2 | 80 | 49 | 10 | 91 |
| gemini-4-hydrogen | 2 | 90 | 49 | 9 | 92 |
| gemini-4-hydrogen | 2 | 95 | 49 | 3 | 98 |
| gemini-4-hydrogen | 2 | 100 | 34 | 0 | 116 |
| llama3.2:3b | 1 | 0 | 7 | 127 | 16 |
| llama3.2:3b | 1 | 50 | 6 | 81 | 63 |
| llama3.2:3b | 1 | 70 | 6 | 79 | 65 |
| llama3.2:3b | 1 | 80 | 5 | 79 | 66 |
| llama3.2:3b | 1 | 90 | 5 | 71 | 74 |
| llama3.2:3b | 1 | 95 | 4 | 63 | 83 |
| llama3.2:3b | 1 | 100 | 4 | 61 | 85 |
| llama3.2:3b | 2 | 0 | 8 | 92 | 50 |
| llama3.2:3b | 2 | 50 | 8 | 89 | 53 |
| llama3.2:3b | 2 | 70 | 8 | 88 | 54 |
| llama3.2:3b | 2 | 80 | 8 | 87 | 55 |
| llama3.2:3b | 2 | 90 | 8 | 71 | 71 |
| llama3.2:3b | 2 | 95 | 5 | 58 | 87 |
| llama3.2:3b | 2 | 100 | 5 | 55 | 90 |
| qwen2.5:7b | 1 | 0 | 20 | 81 | 49 |
| qwen2.5:7b | 1 | 50 | 20 | 81 | 49 |
| qwen2.5:7b | 1 | 70 | 20 | 81 | 49 |
| qwen2.5:7b | 1 | 80 | 20 | 81 | 49 |
| qwen2.5:7b | 1 | 90 | 20 | 80 | 50 |
| qwen2.5:7b | 1 | 95 | 20 | 80 | 50 |
| qwen2.5:7b | 1 | 100 | 20 | 77 | 53 |
| qwen2.5:7b | 2 | 0 | 15 | 133 | 2 |
| qwen2.5:7b | 2 | 50 | 15 | 133 | 2 |
| qwen2.5:7b | 2 | 70 | 15 | 130 | 5 |
| qwen2.5:7b | 2 | 80 | 15 | 121 | 14 |
| qwen2.5:7b | 2 | 90 | 15 | 106 | 29 |
| qwen2.5:7b | 2 | 95 | 15 | 106 | 29 |
| qwen2.5:7b | 2 | 100 | 15 | 106 | 29 |
