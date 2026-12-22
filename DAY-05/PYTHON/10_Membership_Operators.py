# DAY 05 - PYTHON PRACTICE
# ========================================
# BASIC PRACTICE
# ========================================

# Q28. Membership operators.
name = "Python"

print("P" in name)
print("Java" not in name)


# ========================================
# INTERMEDIATE PRACTICE
# ========================================

# Q50. Check whether a username is registered.

users = ["anuradha", "rahul", "priya", "neha"]

username = input("Enter username: ")

print("Already Registered:", username in users)
print("Username Available:", username not in users)


# Q52. Perform a basic email validity check.
# This is not complete email validation.

email = input("Enter email address: ")

valid = "@" in email and "." in email and " " not in email

print("Passes Basic Email Check:", valid)


