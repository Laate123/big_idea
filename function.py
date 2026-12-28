RATE = 15.5 # GH₵ per US dollar. Update this with today’s rate!

def cedis_to_dollars(cedis):
    return cedis / RATE

def dollars_to_cedis(dollars):
    return dollars * RATE

def yen_to_dollor(yen):
    return yen * RATE

while True:
    print("1) Cedis to dollars")
    print("2) Dollars to cedis")
    print("3) Yen to dollar")
    print("Press 'q' to quit")
    print()
    choice = input("Choose 1,2 or 3: ").lower()

    if choice == "q":
        print("Thanks for using the code. Bye")
        break
    
    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Enter a number please")

    if choice == "1":
        print(f"${cedis_to_dollars(amount):.2f}")
        print()
    elif choice == "2":
        print(f"GH₵{dollars_to_cedis(amount):.2f}")
        print()
    elif choice == "3":
        print(f"${yen_to_dollor(amount):.2f}")
        print()