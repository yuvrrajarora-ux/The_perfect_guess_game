import random

# Generate a random number between 1 and 100
n = random.randint(1, 100)

guesses = 0
a = None

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

# Game loop 
while a != n:
    try:
        a = int(input("Enter your guess: "))
        guesses += 1

        if a > n:
            print("📉 Lower number please!")
        elif a < n:
            print("📈 Higher number please!")
        else:
            print(f" You guessed it right! The number was {n}.")
            print(f" You took {guesses} attempts.")
    except ValueError:
        print("❌ Please enter a valid integer.")
