def value(greeting):
    # Apply the greeting rules without treating capitalization as significant.
    greeting = greeting.strip().lower()
    if greeting.startswith("hello"):
        return 0
    if greeting.startswith("h"):
        return 20
    return 100


def main():
    print(f"${value(input('Greeting: '))}")


if __name__ == "__main__":
    main()