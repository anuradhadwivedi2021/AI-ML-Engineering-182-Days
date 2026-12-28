# Day 10 | Lists and loops

Try each question before opening the solution. Compare your result with the sample output.

## Start here

Open the PowerShell terminal in the `AI-ML-182-Days` folder in VS Code. These scripts use only Python 3. If Windows cannot find `python`, try `py`.

```powershell
python .\Day-10\PYTHON\practice.py
python .\Day-10\LEETCODE\solution.py
```

The following commands supply sample input to CodeChef and HackerRank solutions. Run them separately.

```powershell
"8 10 13 7" | python .\Day-10\CODECHEF\solution.py
"6`n4 9 9 2 7 7" | python .\Day-10\HACKERRANK\solution.py

```

## Questions

| No. | Question | File |
|---|---|---|
| 01 | Return all even numbers in a list, including zero and negative even numbers. | [PYTHON/practice.py](PYTHON/practice.py) |
| 02 | Find the total number of problems solved over several days without using sum(). | [PYTHON/practice.py](PYTHON/practice.py) |
| 03 | Find the largest number without using max(). Return None for an empty list. | [PYTHON/practice.py](PYTHON/practice.py) |
| 04 | Remove duplicate skills while preserving their first appearance. | [PYTHON/practice.py](PYTHON/practice.py) |
| 05 | Build a dictionary showing how often each topic occurs. | [PYTHON/practice.py](PYTHON/practice.py) |
| 06 | Find skills shared by two lists. Keep the first list's order and omit duplicates. | [PYTHON/practice.py](PYTHON/practice.py) |
| 07 | Rotate a list one position to the right. Keep the original list unchanged. | [PYTHON/practice.py](PYTHON/practice.py) |
| 08 | Given four weekly counts, how many weeks had at least ten solved problems? | [CODECHEF/solution.py](CODECHEF/solution.py) |
| 09 | Find the second-highest distinct score. The first line gives the number of scores and the next line contains the scores. | [HACKERRANK/solution.py](HACKERRANK/solution.py) |
| 10 | Move all zeros to the end of the list in place. Preserve the relative order of the other numbers. | [LEETCODE/solution.py](LEETCODE/solution.py) |

## Hints and sample results

### 01 - Even Numbers

An even number has a remainder of zero when divided by two.

Try `even_numbers([3, 0, 8, -2, 7])`

Expected output

```text
[0, 8, -2]
```

### 02 - Practice Total

Start the running total at zero. Add each value once.

Try `practice_total([3, 5, 2, 4])`

Expected output

```text
14
```

### 03 - Largest

Start with the first value so the function also works when all numbers are negative.

Try `largest([-7, -2, -10])`

Expected output

```text
-2
```

### 04 - Unique Skills

Use a set to track skills you have seen and a list to keep them in order.

Try `unique_skills(['SQL', 'Python', 'SQL', 'Git', 'Python'])`

Expected output

```text
['SQL', 'Python', 'Git']
```

### 05 - Topic Counts

Use get(topic, 0) to start each new count at zero.

Try `topic_counts(['SQL', 'Python', 'SQL', 'SQL', 'Python'])`

Expected output

```text
{'SQL': 3, 'Python': 2}
```

### 06 - Common Skills

Build a set from the second list. Remove each matching skill from that set after adding it to the result.

Try `common_skills(['Python', 'SQL', 'Git', 'SQL'], ['SQL', 'Python', 'Excel'])`

Expected output

```text
['Python', 'SQL']
```

### 07 - Rotate Right

Place the slice containing the last item before the remaining items. Slicing also works for an empty list.

Try `rotate_right([10, 20, 30, 40])`

Expected output

```text
[40, 10, 20, 30]
```

### 08 - [Practice makes us perfect - PRACTICEPERF](https://www.codechef.com/problems/PRACTICEPERF)

Read four integers from one line. A week with exactly ten problems also counts.

Submit the full script on CodeChef.

Sample input

```text
8 10 13 7
```

Expected output

```text
2
```

### 09 - [Find the Runner-Up Score!](https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem)

Use set() to remove duplicates and sorted() to put the scores in order. Index -2 selects the second-highest score. The input needs two distinct scores.

Use the full script or keep the existing input code in the editor and call runner_up once.

Sample input

```text
6
4 9 9 2 7 7
```

Expected output

```text
7
```

### 10 - [283 - Move Zeroes](https://leetcode.com/problems/move-zeroes/)

The write index marks the next position for a nonzero number. Swap each nonzero value into that position.

Paste the import and the Solution class into LeetCode. The method updates the list in place.

Expected output

```text
[4, 7, -2, 0, 0]
```
