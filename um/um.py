import re


def count(text):
    # Word boundaries prevent counting "um" inside words such as "album".
    return len(re.findall(r"\bum\b", text, flags=re.IGNORECASE))


def main():
    print(count(input("Text: ")))


if __name__ == "__main__":
    main()