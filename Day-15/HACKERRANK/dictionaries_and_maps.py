# Day 15 - HackerRank
# Question: Dictionaries and Maps
# https://www.hackerrank.com/challenges/30-dictionaries-and-maps/problem
# Create a phone book and search contacts.

import sys

n = int(input())
phone_book = {}

for i in range(n):
    name, phone = input().split()
    phone_book[name] = phone

for line in sys.stdin:
    name = line.strip()

    if name in phone_book:
        print(f"{name}={phone_book[name]}")
    else:
        print("Not found")
