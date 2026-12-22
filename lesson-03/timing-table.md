| Passages | Seconds for one search |
| --- | --- |
| 100 | 0.004 |
| 1,000 | 0.020 |
| 10,000 | 0.193 |
| 100,000 | 1.937 |

At this rate one search over 1,000,000 passages would take about 19 seconds (worked out from the last row, not measured).

A rough timing: one run, plain Python 3.15.2, no numpy, on one arm64 Mac. 768 random numbers per passage. Lists are reused above 1,000 passages to save memory.
