contacts = []

def add_contact():
    name = input("Name: ")
    phone = input("Phone: ")
    contacts.append({"name": name, "phone": phone})
    print("Saved!")

def show_contacts():
    if not contacts:
        print("No contacts yet.")
    for c in contacts:
        print(f"{c['name']} - {c['phone']}")

def search_contact():
    term = input("Search for: ").lower()
    for c in contacts:
        if term in c["name"].lower():
            print(f"{c['name']} - {c['phone']}")

while True:
    print("\n1) Add  2) Show all  3) Search  4) Quit")
    choice = input("Choose: ")
    if choice == "1":
        add_contact()
    elif choice == "2":
        show_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        break
