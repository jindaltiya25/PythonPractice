contacts= {}

print("contact list.")
while True:
    print("\n1.Add contact\n2.Show all contact\n3.delete contact\n4.Search contact\n5.exit.")
    choice=input("Enter your choice:")

    if choice=='1':
        name=input("Name:")
        phone=input("Phone:")
        contacts[name] = phone
        print("Contact saved")

    elif choice=='2':
        for name,phone in contacts.items():
            print(f"{name}:{phone}")

    elif choice=='3':
        name=input("Name:")
        if name in contacts:
            del contacts[name]
            print("Deleted successfully.")
        else:
            print("no such contact.")

    elif choice=='4':
        name=input("name:")
        if name in contacts:
            print(f"{name}'s phone:{contacts[name]}")
        else:
            print("contact not found:")

    elif choice=='5':
        break
    else:
        print("Invalid choice.")                                



