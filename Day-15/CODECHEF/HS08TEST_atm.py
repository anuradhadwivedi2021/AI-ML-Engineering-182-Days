# Day 15 - CodeChef
# Question: ATM
# https://www.codechef.com/problems/HS08TEST
# Calculate balance after an ATM withdrawal.

amount, balance = input().split()

amount = int(amount)
balance = float(balance)

if amount % 5 == 0 and balance >= amount + 0.50:
    balance = balance - amount - 0.50

print(f"{balance:.2f}")
