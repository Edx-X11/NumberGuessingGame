import random

ATTEMPTS = 3
LOW, HIGH = 1, 6

# random number between 1 and 6
number = random.randint(LOW, HIGH)

print("Welcome to the Game!")
print(f"You have {ATTEMPTS} attempts to guess the correct number between {LOW} and {HIGH}.")

attempt = 0
while attempt < ATTEMPTS:
    print("Attempt", attempt + 1)
    try:
        guess = input("Enter your guess: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")
        break

    # A typo or an out-of-range number doesn't use up an attempt
    if not guess.isdigit():
        print("Invalid input. Please enter a valid number.")
        continue
    guess = int(guess)
    if guess < LOW or guess > HIGH:
        print(f"Please enter a number between {LOW} and {HIGH}.")
        continue

    attempt += 1
    if guess == number:
        print("Congratulations! You guessed correctly!")
        break
    if attempt == ATTEMPTS:
        print("Sorry, you have used all your attempts. The correct number was", number)
    # Hints only while there are attempts left
    elif guess > number:
        print("Your guess is too high.")
    else:
        print("Your guess is too low.")
