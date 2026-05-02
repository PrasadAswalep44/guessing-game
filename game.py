print("Hello, Prasad")

import random

secret_number = random.randint(1, 100)
tries = 0
print("I'm thinking of a number between 1 and 100.")

while True:
    guess = input("What's your guess? ")
    guess = int(guess)
    tries = tries + 1

    if guess == secret_number:
        print("You got it in", tries, "tries!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")