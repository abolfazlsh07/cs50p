def convert(text):
    # Replace the longer smiley first so replacement text is not reprocessed.
    return text.replace(":)", "🙂").replace(":(", "🙁")


def main():
    print(convert(input()))


if __name__ == "__main__":
    main()