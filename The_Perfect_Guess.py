import random

print("choose difficulty level")
choice = int(input("Enter 1 for easy ,2 for medium ,3 for hard : "))

if(choice == 1):
    print("game difficulty = easy")
    print("Guess the number between 1 to 50")
    print("you have 6 chances to win the game")
    number = random.randint(1, 50)
    guess = 0
    for i in range (0,6):
        user_guess = int(input("Enter the guessed number:"))
        if user_guess > 50 or user_guess < 1:
            print("Invalid Guess")
        elif user_guess == number:
            guess = guess + 1
            print(f"number = {number} ")
            print(f"You guessed the number in {guess} guesses")
            print("Congratulations! You won")
            break
        else:
            if user_guess > number:
                guess = guess + 1
                print(f"Number of guesses = {guess}")
                print("number is smaller than your guess")
            elif user_guess < number:
                guess = guess + 1
                print(f"Number of guesses = {guess}")
                print("number is larger than your guess")
    else:
        print(f"Number of guesses = {guess}")
        print(f"number = {number}")
        print("You lost")


elif(choice == 2):
    print("game difficulty = medium")
    print("Guess the number between 1 to 100")
    print("you have 7 chances to win the game")
    number = random.randint(1, 100)
    guess = 0
    for i in range (0,7):
        user_guess = int(input("Enter the guessed number:"))
        if user_guess > 100 or user_guess < 1:
            print("Invalid Guess")
        elif user_guess == number:
            guess = guess + 1
            print(f"number = {number} ")
            print(f"You guessed the number in {guess} guesses")
            print("Congratulations! You won")
            break
        else:
            if user_guess > number:
                guess = guess + 1
                print(f"Number of guesses = {guess}")
                print("number is smaller than your guess")
            elif user_guess < number:
                guess = guess + 1
                print(f"Number of guesses = {guess}")
                print("number is larger than your guess")
    else:
        print(f"Number of guesses = {guess}")
        print(f"number = {number}")
        print("You lost")


elif(choice == 3):
    print("game difficulty = hard")
    print("Guess the number between 1 to 500")
    print("you have 8 chances to win the game")
    number = random.randint(1, 500)
    guess = 0
    for i in range (0,8):
        user_guess = int(input("Enter the guessed number:"))
        if user_guess > 500 or user_guess < 1:
            print("Invalid Guess")
        elif user_guess == number:
            guess = guess + 1
            print(f"number = {number} ")
            print(f"You guessed the number in {guess} guesses")
            print("Congratulations! You won")
            break
        else:
            if user_guess > number:
                guess = guess + 1
                print(f"Number of guesses = {guess}")
                print("number is smaller than your guess")
            elif user_guess < number:
                guess = guess + 1
                print(f"Number of guesses = {guess}")
                print("number is larger than your guess")
    else:
        print(f"Number of guesses = {guess}")
        print(f"number = {number}")
        print("You lost")

else:
    print("Invalid Choice")