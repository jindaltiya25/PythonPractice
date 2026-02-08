import random

number= random.randint(1,10)
guess = int(input("Enter a number b/w 1 to 10:"))

if guess == number:
    print("your guess is correct.")
elif guess < number:
    print("Too low! Try again.")
else:
    print("Too high.")

print(f"The correct number was: {number}")            