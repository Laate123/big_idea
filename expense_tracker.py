import json

FILE = "expenses.json"

def load_expenses():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

expenses = load_expenses()

while True:
    print("\n1) Add expense  2) Show total  3) Quit")
    choice = input("Choose: ")
    if choice == "1":
        item = input("What was it for? ")
        try:
            amount = float(input("Amount (GH₵): "))
        except ValueError:
            print("Invalid amount.")
            continue
        expenses.append({"item": item, "amount": amount})
        save_expenses(expenses)
        print("Saved.")
    elif choice == "2":
        total = sum(e["amount"] for e in expenses)
        print(f"Total spent: GH₵{total:.2f}")
    elif choice == "3":
        break