# Mini Project - Contact Book

contacts = {}

while True:
    print("\n1. Add or Update Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone number: ").strip()

        if name and phone.isdigit() and len(phone) == 10:
            contacts[name] = phone
            print("Contact saved")
        else:
            print("Invalid name or phone number")

    elif choice == "2":
        for name, phone in contacts.items():
            print(name, phone)

    elif choice == "3":
        name = input("Search name: ")
        print(contacts.get(name, "Contact not found"))

    elif choice == "4":
        name = input("Delete name: ")

        if name in contacts:
            del contacts[name]
            print("Contact deleted")
        else:
            print("Contact not found")

    elif choice == "5":
        break

    else:
        print("Invalid choice")
