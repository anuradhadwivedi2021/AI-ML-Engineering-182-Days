"""Day 10 | Lists | Python 3"""


# Q01. Return all even numbers in a list, including zero and negative even numbers.
# Hint - An even number has a remainder of zero when divided by two.
# Example - even_numbers([3, 0, 8, -2, 7]) -> [0, 8, -2]
def even_numbers(numbers):
    result = []
    for number in numbers:
        if number % 2 == 0:
            result.append(number)
    return result


# Q02. Find the total number of problems solved over several days without using sum().
# Hint - Start the running total at zero. Add each value once.
# Example - practice_total([3, 5, 2, 4]) -> 14
def practice_total(counts):
    total = 0
    for count in counts:
        total += count
    return total


# Q03. Find the largest number without using max(). Return None for an empty list.
# Hint - Start with the first value so the function also works when all numbers are negative.
# Example - largest([-7, -2, -10]) -> -2
def largest(numbers):
    if not numbers:
        return None

    best = numbers[0]
    for number in numbers:
        if number > best:
            best = number
    return best


# Q04. Remove duplicate skills while preserving their first appearance.
# Hint - Use a set to track skills you have seen and a list to keep them in order.
# Example - unique_skills(['SQL', 'Python', 'SQL', 'Git', 'Python']) -> ['SQL', 'Python', 'Git']
def unique_skills(skills):
    seen = set()
    result = []
    for skill in skills:
        if skill not in seen:
            result.append(skill)
            seen.add(skill)
    return result


# Q05. Build a dictionary showing how often each topic occurs.
# Hint - Use get(topic, 0) to start each new count at zero.
# Example - topic_counts(['SQL', 'Python', 'SQL', 'SQL', 'Python']) -> {'SQL': 3, 'Python': 2}
def topic_counts(topics):
    counts = {}
    for topic in topics:
        counts[topic] = counts.get(topic, 0) + 1
    return counts


# Q06. Find skills shared by two lists. Keep the first list's order and omit duplicates.
# Hint - Build a set from the second list. Remove each matching skill from that set after adding it to the result.
# Example - common_skills(['Python', 'SQL', 'Git', 'SQL'], ['SQL', 'Python', 'Excel']) -> ['Python', 'SQL']
def common_skills(first, second):
    remaining = set(second)
    result = []
    for skill in first:
        if skill in remaining:
            result.append(skill)
            remaining.remove(skill)
    return result


# Q07. Rotate a list one position to the right. Keep the original list unchanged.
# Hint - Place the slice containing the last item before the remaining items. Slicing also works for an empty list.
# Example - rotate_right([10, 20, 30, 40]) -> [40, 10, 20, 30]
def rotate_right(numbers):
    return numbers[-1:] + numbers[:-1]


if __name__ == "__main__":
    print("Q01.", even_numbers([3, 0, 8, -2, 7]))
    print("Q02.", practice_total([3, 5, 2, 4]))
    print("Q03.", largest([-7, -2, -10]))
    print("Q04.", unique_skills(['SQL', 'Python', 'SQL', 'Git', 'Python']))
    print("Q05.", topic_counts(['SQL', 'Python', 'SQL', 'SQL', 'Python']))
    print("Q06.", common_skills(['Python', 'SQL', 'Git', 'SQL'], ['SQL', 'Python', 'Excel']))
    print("Q07.", rotate_right([10, 20, 30, 40]))
