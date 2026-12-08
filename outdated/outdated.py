from datetime import datetime


def parse_date(value):
    # Accept both date formats used in the exercise.
    for date_format in ("%m/%d/%Y", "%B %d, %Y"):
        try:
            return datetime.strptime(value, date_format).date()
        except ValueError:
            continue
    return None


def main():
    while True:
        date = parse_date(input("Date: ").strip())
        if date is not None:
            print(date.isoformat())
            break


if __name__ == "__main__":
    main()