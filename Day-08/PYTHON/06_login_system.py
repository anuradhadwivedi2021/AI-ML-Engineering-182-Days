# Educational simulation only

attempts = 3

while attempts > 0:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "python123":
        print("Login Successful")
        break
    else:
        attempts -= 1
        print("Incorrect credentials")
        print("Remaining Attempts:", attempts)

if attempts == 0:
    print("Account Locked")
