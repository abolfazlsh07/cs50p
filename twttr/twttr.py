VOWELS = "aeiouAEIOU"


def shorten(word):
    # Preserve the original characters and remove vowels in either case.
    return "".join(character for character in word if character not in VOWELS)


def main():
    print(shorten(input("Input: ")))


if __name__ == "__main__":
    main()