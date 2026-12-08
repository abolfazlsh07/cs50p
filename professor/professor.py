import random


def generate_integer(level):
    if level not in (1, 2, 3):
        raise ValueError("Level must be 1, 2, or 3")
    lower = 0 if level == 1 else 10 ** (level - 1)
    upper = 10**level - 1
    return random.randint(lower, upper)


def main():
    while True:
        try:
            level = int(input("Level: "))
            if level in (1, 2, 3):
                break
        except ValueError:
            pass

    score = 0
    for _ in range(10):
        x, y = generate_integer(level), generate_integer(level)
        # Each problem allows three attempts before revealing the answer.
        for attempt in range(3):
            try:
                answer = int(input(f"{x} + {y} = "))
            except ValueError:
                answer = None
            if answer == x + y:
                score += 1
                break
            print("EEE")
        else:
            print(f"{x} + {y} = {x + y}")
    print(f"Score: {score}")


if __name__ == "__main__":
    main()