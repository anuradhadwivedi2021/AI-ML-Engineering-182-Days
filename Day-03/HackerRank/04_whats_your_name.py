# Question 04: What's Your Name?
# Platform: HackerRank
# Difficulty: Easy
# Topic: Strings, Functions, F-strings
# Problem ID: whats-your-name

def print_full_name(first, last):
    print(f"Hello {first} {last}! You just delved into python.")


if __name__ == "__main__":
    first_name = input()
    last_name = input()

    print_full_name(first_name, last_name)

# Sample Input:
# Anuradha
# Dwivedi

# Expected Output:
# Hello Anuradha Dwivedi! You just delved into python.
