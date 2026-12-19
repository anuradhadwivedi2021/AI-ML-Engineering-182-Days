# LeetCode 2469 - Convert the Temperature
# Difficulty: Easy
# Question: Convert Celsius into Kelvin and Fahrenheit.
# Topic: Variables, Arithmetic Operators
# Time Complexity: O(1)
# Space Complexity: O(1)

from typing import List

class Solution:
    def convertTemperature(self, celsius: float) -> List[float]:
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32

        return [kelvin, fahrenheit]


# Test Case
if __name__ == "__main__":
    obj = Solution()
    print(obj.convertTemperature(36.50))

# Expected Output: [309.65, 97.7]
