import csv
import sys


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python scourgify.py input.csv output.csv")
    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source)
            if not {"name", "house"}.issubset(reader.fieldnames or []):
                raise ValueError("Input CSV must contain name and house columns")
            with open(sys.argv[2], "w", newline="", encoding="utf-8") as destination:
                writer = csv.DictWriter(destination, fieldnames=["first", "last", "house"])
                writer.writeheader()
                for row in reader:
                    # The input name is stored as "last, first".
                    last, first = row["name"].split(", ", 1)
                    writer.writerow({"first": first, "last": last, "house": row["house"]})
    except (OSError, ValueError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()