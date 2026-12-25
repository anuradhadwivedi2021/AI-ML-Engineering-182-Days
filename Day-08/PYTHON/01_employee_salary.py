name = input("Enter employee name: ")
salary = float(input("Enter salary: "))

if salary < 0:
    print("Invalid salary")
else:
    if salary < 20000:
        bonus = salary * 0.15
    elif salary < 30000:
        bonus = salary * 0.10
    else:
        bonus = salary * 0.05

    print("Employee:", name)
    print("Bonus:", bonus)
    print("Final Salary:", salary + bonus)
