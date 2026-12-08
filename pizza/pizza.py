import csv
import sys

from tabulate import tabulate


def main():
    if len(sys.argv) != 2 or not sys.argv[1].lower().endswith(".csv"):
        sys.exit("Usage: python pizza.py menu.csv")
    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as file:
            rows = list(csv.reader(file))
    except OSError as error:
        sys.exit(str(error))
    if not rows:
        sys.exit("Menu CSV is empty")
    # The first row supplies column labels; the rest are menu entries.
    print(tabulate(rows[1:], headers=rows[0], tablefmt="grid"))


if __name__ == "__main__":
    main()