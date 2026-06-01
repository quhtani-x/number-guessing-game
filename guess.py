import random

# this is the classic guess the number game
# i made 3 difficulty levels, each one has range and number of tries

LEVELS = {
    "easy": (1, 50, 10),
    "normal": (1, 100, 7),
    "hard": (1, 500, 8),
}


def play(low, high, tries):
    # i pick the secret number here
    secret = random.randint(low, high)
    print(f"\nguessing a number between {low} and {high}. you got {tries} tries.")

    for t in range(1, tries + 1):
        left = tries - t + 1
        try:
            guess = int(input(f"[{left} left] your guess: "))
        except ValueError:
            # if they dont type a number i just skip
            print("  thats not a number lol")
            continue

        if guess == secret:
            print(f"  got it in {t}! the number was {secret}.")
            return True
        elif guess < secret:
            print("  too low")
        else:
            print("  too high")

    # ran out of tries here
    print(f"  out of tries, it was {secret}.")
    return False


def main():
    print("== number guessing game ==")
    while True:
        level = input("pick level (easy/normal/hard): ").strip().lower()
        if level not in LEVELS:
            print("just type easy, normal or hard")
            continue
        low, high, tries = LEVELS[level]
        play(low, high, tries)

        # ask if they wanna keep playing
        again = input("play again? (y/n): ").strip().lower()
        if again != "y":
            print("bye")
            break


if __name__ == "__main__":
    main()
