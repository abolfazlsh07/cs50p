def convert(text):
    converted = []
    for character in text:
        if character.isupper():
            # Convert each uppercase boundary into an underscore and lowercase letter.
            converted.extend(("_", character.lower()))
        else:
            converted.append(character)
    return "".join(converted)


def main():
    print(convert(input("camelCase: ")))


if __name__ == "__main__":
    main()