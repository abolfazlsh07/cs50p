import sys


def count_lines(text):
    # Count only nonblank, non-comment Python source lines.
    return sum(
        1
        for line in text.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    )


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith(".py"):
        sys.exit("Usage: python lines.py file.py")
    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            print(count_lines(file.read()))
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()