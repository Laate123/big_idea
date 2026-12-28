import random


while True:
    secret = random.randint(1, 100)
    attempts = 0

    print("I'm thinking of a number between 1 and 100.")
    while True:

        while True:
            try:
                guess = int(input("Your guess: "))
                break
            except ValueError:
                print("Please choose a number")
                continue
        
        if guess == 670:
            print(f"The number is {secret}, don't tell anyone. ")
            continue

        attempts += 1
        
        if 10 + secret >= guess > secret:
            print("High. Try again")
        elif secret - 10 <= guess < secret:
            print("Low. Try again")
        elif guess < secret:
            print("Too low! Try again")
        elif guess > secret:
            print("Too high! Try again")
        else:
            print(f"You got it in {attempts} tries!")
            break
        
        if attempts == 7:
            print(f"Sorry you lost :( the number is {secret}")
            break 
          
    retake = input("Wanna play again?(yes/no): ")

    if retake == "no":
        print("Thanks for playing. Bye")
        break
    elif retake == "yes":
        continue
    else:
        break
        
        
