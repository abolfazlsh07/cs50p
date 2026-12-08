import re


def shorten(text):
    # Match the filler as a complete word, not as part of another word.
    shortened = re.sub(r"\bum\b", "", text, flags=re.IGNORECASE)
    return re.sub(r" {2,}", " ", shortened).strip()


def main():
    print(shorten(input("Text: ")))


if __name__ == "__main__":
    main()