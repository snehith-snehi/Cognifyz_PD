import random

print("Welcome to the Number Guesser Game!")

# Get range from user
lower = int(input("Enter the lower bound of the range: "))
upper = int(input("Enter the upper bound of the range: "))

# Generate random number within the range
secret_number = random.randint(lower, upper)

print(f"\nI have selected a number between {lower} and {upper}. Try to guess it!")

while True:
    guess = int(input("Enter your guess: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed the correct number!")
        break
