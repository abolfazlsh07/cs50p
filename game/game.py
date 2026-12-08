import random


def main():
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                break
        except ValueError:
            pass

    number = random.randint(1, level)
    # Keep asking until the player guesses the selected number.
    while True:
        try:
            guess = int(input("Guess: "))
        except ValueError:
            continue
        if guess < 1:
            continue
        if guess < number:
            print("Too small!")
        elif guess > number:
            print("Too large!")
        else:
            print("Just right!")
            break


if __name__ == "__main__":
    main()