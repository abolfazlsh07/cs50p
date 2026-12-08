import emoji


def main():
    text = input("Input: ")
    # Alias mode supports common shortcodes such as :thumbs_up:.
    print(f"Output: {emoji.emojize(text, language='alias')}")


if __name__ == "__main__":
    main()