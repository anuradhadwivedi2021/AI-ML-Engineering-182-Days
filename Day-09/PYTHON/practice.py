"""Day 09 | Strings | Python 3"""


# Q01. How many vowels are in your name? Count both uppercase and lowercase letters.
# Hint - Convert the text to lowercase. Check each character against the five vowels.
# Example - count_vowels('Anuradha') -> 4
def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count


# Q02. Reverse the word Python.
# Hint - A slice with a step of -1 reads the string from the last character to the first.
# Example - reverse_text('Python') -> nohtyP
def reverse_text(text):
    return text[::-1]


# Q03. Count the words in a sentence. Ignore extra spaces.
# Hint - Calling split() without an argument handles spaces, tabs and line breaks.
# Example - count_words('  I love   Python and SQL  ') -> 5
def count_words(sentence):
    words = sentence.split()
    return len(words)


# Q04. How many times does a given letter occur in a text? Ignore case.
# Hint - Convert the text and the target letter to lowercase before calling count().
# Example - count_letter('Anuradha', 'a') -> 3
def count_letter(text, letter):
    return text.lower().count(letter.lower())


# Q05. Extract the digits from a course code and keep any leading zeros.
# Hint - Build a string. Converting the result to an integer would remove leading zeros.
# Example - extract_digits('AI-09-ML-26') -> 0926
def extract_digits(text):
    digits = []
    for char in text:
        if char.isdigit():
            digits.append(char)
    return "".join(digits)


# Q06. Reverse each word while keeping the words in their original order.
# Hint - Split the sentence, reverse each word with [::-1] and join the words with a single space.
# Example - reverse_each_word('Learn Python today') -> nraeL nohtyP yadot
def reverse_each_word(sentence):
    result = []
    for word in sentence.split():
        result.append(word[::-1])
    return " ".join(result)


# Q07. Do two phrases contain the same letters with the same frequencies? Ignore case and whitespace.
# Hint - Remove whitespace, convert both phrases to lowercase and sort their characters. Punctuation counts in this exercise.
# Example - are_anagrams('Dormitory', 'Dirty room') -> True
def are_anagrams(first, second):
    a = "".join(first.lower().split())
    b = "".join(second.lower().split())
    return sorted(a) == sorted(b)


if __name__ == "__main__":
    print("Q01.", count_vowels('Anuradha'))
    print("Q02.", reverse_text('Python'))
    print("Q03.", count_words('  I love   Python and SQL  '))
    print("Q04.", count_letter('Anuradha', 'a'))
    print("Q05.", extract_digits('AI-09-ML-26'))
    print("Q06.", reverse_each_word('Learn Python today'))
    print("Q07.", are_anagrams('Dormitory', 'Dirty room'))
