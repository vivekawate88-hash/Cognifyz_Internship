
import random

num = random.randint(1, 10)

while True:
    a = int(input("Enter the number between 1 to 10: "))

    if a == num:
        print("You guessed the correct number!")
        break

    elif num > a:
        print("Guess a greater number")

    else:
        print("Guess a lower number")
S