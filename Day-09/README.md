# Day 09 | Strings and slicing

Try each question before opening the solution. Compare your result with the sample output.

## Start here

Open the PowerShell terminal in the `AI-ML-182-Days` folder in VS Code. These scripts use only Python 3. If Windows cannot find `python`, try `py`.

```powershell
python .\Day-09\PYTHON\practice.py
python .\Day-09\LEETCODE\solution.py
```

The following commands supply sample input to CodeChef and HackerRank solutions. Run them separately.

```powershell
"3`n1234`n7`n908" | python .\Day-09\CODECHEF\solution.py
"CodeXAni 09!" | python .\Day-09\HACKERRANK\solution.py

```

## Questions

| No. | Question | File |
|---|---|---|
| 01 | How many vowels are in your name? Count both uppercase and lowercase letters. | [PYTHON/practice.py](PYTHON/practice.py) |
| 02 | Reverse the word Python. | [PYTHON/practice.py](PYTHON/practice.py) |
| 03 | Count the words in a sentence. Ignore extra spaces. | [PYTHON/practice.py](PYTHON/practice.py) |
| 04 | How many times does a given letter occur in a text? Ignore case. | [PYTHON/practice.py](PYTHON/practice.py) |
| 05 | Extract the digits from a course code and keep any leading zeros. | [PYTHON/practice.py](PYTHON/practice.py) |
| 06 | Reverse each word while keeping the words in their original order. | [PYTHON/practice.py](PYTHON/practice.py) |
| 07 | Do two phrases contain the same letters with the same frequencies? Ignore case and whitespace. | [PYTHON/practice.py](PYTHON/practice.py) |
| 08 | For each number, add its first and last digits. The first input line gives the number of test cases. | [CODECHEF/solution.py](CODECHEF/solution.py) |
| 09 | Swap uppercase and lowercase letters. Leave digits and spaces unchanged. | [HACKERRANK/solution.py](HACKERRANK/solution.py) |
| 10 | Does the phrase read the same in both directions after removing punctuation and spaces? Keep digits and ignore case. | [LEETCODE/solution.py](LEETCODE/solution.py) |

## Hints and sample results

### 01 - Count Vowels

Convert the text to lowercase. Check each character against the five vowels.

Try `count_vowels('Anuradha')`

Expected output

```text
4
```

### 02 - Reverse Text

A slice with a step of -1 reads the string from the last character to the first.

Try `reverse_text('Python')`

Expected output

```text
nohtyP
```

### 03 - Count Words

Calling split() without an argument handles spaces, tabs and line breaks.

Try `count_words('  I love   Python and SQL  ')`

Expected output

```text
5
```

### 04 - Count Letter

Convert the text and the target letter to lowercase before calling count().

Try `count_letter('Anuradha', 'a')`

Expected output

```text
3
```

### 05 - Extract Digits

Build a string. Converting the result to an integer would remove leading zeros.

Try `extract_digits('AI-09-ML-26')`

Expected output

```text
0926
```

### 06 - Reverse Each Word

Split the sentence, reverse each word with [::-1] and join the words with a single space.

Try `reverse_each_word('Learn Python today')`

Expected output

```text
nraeL nohtyP yadot
```

### 07 - Are Anagrams

Remove whitespace, convert both phrases to lowercase and sort their characters. Punctuation counts in this exercise.

Try `are_anagrams('Dormitory', 'Dirty room')`

Expected output

```text
True
```

### 08 - [First and Last Digit - FLOW004](https://www.codechef.com/problems/FLOW004)

Read each number as a string. For a single digit, the first and last positions refer to the same digit.

Submit the full script on CodeChef.

Sample input

```text
3
1234
7
908
```

Expected output

```text
5
14
17
```

### 09 - [sWAP cASE](https://www.hackerrank.com/challenges/swap-case/problem)

The swapcase() method returns a new string with the case of each letter reversed.

If the editor provides the input code, paste only the swap_case function.

Sample input

```text
CodeXAni 09!
```

Expected output

```text
cODExaNI 09!
```

### 10 - [125 - Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)

Keep letters and digits with isalnum(), convert to lowercase and compare the sequence with its reverse.

Paste the Solution class into the LeetCode editor.

Expected output

```text
True
False
True
```
