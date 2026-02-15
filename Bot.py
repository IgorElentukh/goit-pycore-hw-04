def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter your command: ")
        command, *args = parse_input(user_input)

        if command in ["exit", "close"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    name, phone = args

    if name in contacts:
        contacts[name] = phone
        return f"Contact updated. New tel. number for {name} - {phone}"
    else:
        return "Contact not found"
    

def show_phone(args, contacts):
    name = args[0]

    if name in contacts:
        phone = contacts[name]
        return f"Phone number for contact {name} is {phone}"
    else:
        return "Contact not found."


def show_all(contacts):
    if not contacts:
        print("No contacts found.")

    result = ""

    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()


if __name__ == "__main__":
    main()

    