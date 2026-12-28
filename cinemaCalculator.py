while True:
    try:
        age = int(input("What is your age: "))
        break
    except ValueError:
        print("Enter a number")
        print()

day = input("Is it a weekday or weekend. Choose a/b: ").lower()

def calculateCinema(age,num=0):
    if age < 12:
        print(f"Your ticket price is GHc{20 + num}")
    elif 12 <= age <60:
        print(f"Your ticket price is GHc{40 + num}")
    elif age >= 60:
        print(f"Your ticket price is GHc{25 + num}")
    

if day == "a":
    calculateCinema(age)
elif day == "b":
    calculateCinema(age,5)
else:
    print("Get out!")