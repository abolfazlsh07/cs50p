import inflect


def main():
    names = []
    while True:
        try:
            names.append(input("Name: "))
        except EOFError:
            break
    # Let inflect format one name, two names, and longer lists correctly.
    print(f"Adieu, adieu, to {inflect.engine().join(names)}")


if __name__ == "__main__":
    main()