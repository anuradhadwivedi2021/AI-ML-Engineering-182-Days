# Day 01 - LeetCode Python Practice

**Author:** Anuradha Dwivedi
**Journey:** 182 Days AI/ML Engineer Journey
**Language:** Python 3
**Difficulty:** Easy
**Topic:** Python Fundamentals and Mathematical Operations

---

## Problem List

| Problem No. | Problem Name | Difficulty |
|---|---|---|
| 2235 | Add Two Integers | Easy |
| 2469 | Convert the Temperature | Easy |
| 2413 | Smallest Even Multiple | Easy |
| 2769 | Find the Maximum Achievable Number | Easy |
| 2520 | Count the Digits That Divide a Number | Easy |

---

# Question 01 - 2235. Add Two Integers

## Problem Link

https://leetcode.com/problems/add-two-integers/

## Problem Statement

Given two integers num1 and num2, return their sum.

## Concepts Used

- Variables
- Integer data type
- Addition operator
- Functions
- Return statement

## Python Solution

```python
class Solution:
    def sum(self, num1: int, num2: int) -> int:
        result = num1 + num2
        return result
```

## Example

Input:

num1 = 12
num2 = 5

Output:

17

## Explanation

Add num1 and num2 using the addition operator and return the result.

12 + 5 = 17

## Complexity

- Time Complexity: O(1)
- Space Complexity: O(1)

---

# Question 02 - 2469. Convert the Temperature

## Problem Link

https://leetcode.com/problems/convert-the-temperature/

## Problem Statement

Given a temperature in Celsius, convert it into Kelvin and Fahrenheit. Return both values in a list.

## Formula

Kelvin = Celsius + 273.15

Fahrenheit = Celsius * 1.80 + 32

## Concepts Used

- Variables
- Float data type
- Arithmetic operators
- List
- Return statement

## Python Solution

```python
from typing import List

class Solution:
    def convertTemperature(self, celsius: float) -> List[float]:
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32

        return [kelvin, fahrenheit]
```

## Example

Input:

celsius = 36.50

Output:

[309.65, 97.70]

## Explanation

Kelvin = 36.50 + 273.15 = 309.65

Fahrenheit = 36.50 * 1.80 + 32 = 97.70

## Complexity

- Time Complexity: O(1)
- Space Complexity: O(1)

---

# Question 03 - 2413. Smallest Even Multiple

## Problem Link

https://leetcode.com/problems/smallest-even-multiple/

## Problem Statement

Given a positive integer n, return the smallest positive integer that is a multiple of both 2 and n.

## Concepts Used

- Integer data type
- Modulus operator
- Multiplication operator
- Conditional statements

## Python Solution

```python
class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return n * 2
```

## Example 01

Input:

n = 5

Output:

10

## Example 02

Input:

n = 6

Output:

6

## Explanation

If n is already even, return n.

If n is odd, multiply it by 2 to obtain the smallest even multiple.

## Complexity

- Time Complexity: O(1)
- Space Complexity: O(1)

---

# Question 04 - 2769. Find the Maximum Achievable Number

## Problem Link

https://leetcode.com/problems/find-the-maximum-achievable-number/

## Problem Statement

Given two integers num and t, find the maximum achievable number x that can be made equal to num using at most t operations.

Each operation can change both numbers by one.

## Concepts Used

- Variables
- Addition operator
- Multiplication operator
- Mathematical reasoning

## Python Solution

```python
class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        result = num + 2 * t
        return result
```

## Example

Input:

num = 4
t = 1

Output:

6

## Explanation

The difference between x and num can decrease by at most 2 in one operation.

Therefore:

Maximum achievable number = num + 2 * t

4 + 2 * 1 = 6

## Complexity

- Time Complexity: O(1)
- Space Complexity: O(1)

---

# Question 05 - 2520. Count the Digits That Divide a Number

## Problem Link

https://leetcode.com/problems/count-the-digits-that-divide-a-number/

## Problem Statement

Given an integer num whose digits are nonzero, count how many of its digits divide num without leaving a remainder.

## Concepts Used

- Variables
- String conversion
- Integer conversion
- For loop
- Modulus operator
- Conditional statements

## Python Solution

```python
class Solution:
    def countDigits(self, num: int) -> int:
        count = 0

        for digit in str(num):
            digit = int(digit)

            if num % digit == 0:
                count += 1

        return count
```

## Example

Input:

num = 121

Output:

2

## Explanation

Digits: 1, 2, 1

121 % 1 = 0

121 % 2 = 1

121 % 1 = 0

Two digits divide the original number completely.

Therefore, the answer is 2.

## Complexity

- Time Complexity: O(d), where d is the number of digits
- Space Complexity: O(d), due to string conversion

---

# Learning Progress

## Topics Practiced

- Python variables
- Integer and float data types
- Arithmetic operators
- Modulus operator
- Functions
- Return statements
- Type conversion
- Basic mathematical problem solving

## Preview of Upcoming Topics

- Conditional statements
- For loops
- Time and space complexity

## Practice Tracker

- [ ] 2235. Add Two Integers
- [ ] 2469. Convert the Temperature
- [ ] 2413. Smallest Even Multiple
- [ ] 2769. Find the Maximum Achievable Number
- [ ] 2520. Count the Digits That Divide a Number

Mark each problem as completed after independently solving and submitting it on LeetCode.

---

**Author:** Anuradha Dwivedi

**Goal:** Become an AI/ML Engineer

**Learning. Practicing. Building. Improving.**

