from datetime import date

import inflect


def minutes_since_birth(birth_date):
    # Convert elapsed days into minutes, as required by the exercise.
    return (date.today() - birth_date).days * 24 * 60


def main():
    try:
        birthday = date.fromisoformat(input("Date of Birth: ").strip())
    except ValueError:
        raise SystemExit("Invalid date")
    words = inflect.engine().number_to_words(
        minutes_since_birth(birthday), andword=""
    )
    print(f"{words.capitalize()} minutes")


if __name__ == "__main__":
    main()