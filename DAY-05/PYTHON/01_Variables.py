# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q4. Create variables.
name = "Anuradha"
age = 21
city = "Pune"
print(name, age, city)

# Q5. Multiple variable assignment.
a, b, c = 10, 20, 30
print(a, b, c)

# Q6. Assign same value.
a = b = c = 100
print(a, b, c)

# Q7. Swap two variables.
a = 10
b = 20
a, b = b, a
print(a, b)

# Q8. Calculate total marks.
m1, m2, m3, m4, m5 = 85, 90, 75, 80, 85
print("Total:", m1 + m2 + m3 + m4 + m5)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q32. Calculate gross and net salary.

basic = float(input("Enter basic salary: "))

hra = basic * 0.20
da = basic * 0.10
pf = basic * 0.12

gross = basic + hra + da
net = gross - pf

print("Gross Salary:", gross)
print("Net Salary:", net)


