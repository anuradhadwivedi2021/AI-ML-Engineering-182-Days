# CodeChef FLOW006 - Sum of Digits

t = int(input())

for i in range(t):
    n = int(input())
    total = 0

    while n > 0:
        total += n % 10
        n //= 10

    print(total)
