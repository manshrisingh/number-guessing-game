import random


def choose_difficulty():
    """Ask the player to pick a difficulty level and return (range_max, max_attempts)."""
    print("\nChoose a difficulty:")
    print("1. Easy   (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard   (1-200, 6 attempts)")

    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == "1":
        return 50, 10
    elif choice == "2":
        return 100, 7
    elif choice == "3":
        return 200, 6
    else:
        print("Invalid choice, defaulting to Medium.")
        return 100, 7


def get_valid_guess(range_max):
    """Keep asking until the player enters a valid integer within range."""
    while True:
        guess_input = input(f"Enter your guess (1-{range_max}): ").strip()
        if guess_input.isdigit():
            guess = int(guess_input)
            if 1 <= guess <= range_max:
                return guess
            else:
                print(f"Please enter a number between 1 and {range_max}.")
        else:
            print("That's not a valid number. Try again.")


def play_game():
    range_max, max_attempts = choose_difficulty()
    secret_number = random.randint(1, range_max)
    attempts_used = 0

    print(f"\nI'm thinking of a number between 1 and {range_max}.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts_used < max_attempts:
        guess = get_valid_guess(range_max)
        attempts_used += 1

        if guess == secret_number:
            print(f"\n🎉 Correct! You guessed it in {attempts_used} attempt(s).")
            return
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        attempts_left = max_attempts - attempts_used
        if attempts_left > 0:
            print(f"Attempts left: {attempts_left}\n")

    print(f"\n Out of attempts! The number was {secret_number}.")


def main():
    print("=== Number Guessing Game ===")

    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()