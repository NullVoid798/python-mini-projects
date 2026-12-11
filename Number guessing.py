import random 

def game():

    diff_level = int(input(" ==Guess the number== \n 1.Easy \n 2.Medium \n 3.Hard"))

    if diff_level == 1:
        secret_number = random.randint(1, 50)
        max_attempts = 10
    elif diff_level == 2:
        secret_number = random.randint(1, 100)
        max_attempts = 7
    elif diff_level == 3:
        secret_number = random.randint(1, 500)
        max_attempts = 5
    else:
        print("You can only choose from 1, 2 or 3")
        return game()

    attempts = 0

    while True:

        guess = int(input("Guess a number: "))
        attempts += 1

        if guess == secret_number:
            print("Correct")
            print("You guessed the number in", attempts, "attempts!")
            break

        elif guess > secret_number:
            print("Too high")

        else:
            print("Too low")
        
        if attempts >= max_attempts:
            print("You lost!🤣🤣😂😂", "\n", "The final answer is", secret_number)
            break

game()

play_again = input("Do you want to play again? \n 1. If yes \n 2. If not")

if play_again == "1":
    game()

else:
    print("Thanks for playing")
            