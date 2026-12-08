def is_valid(s):
    if not 2 <= len(s) <= 6 or not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False

    digits_started = False
    for character in s[2:]:
        if character.isdigit():
            # License plate numbers cannot begin with zero.
            if not digits_started and character == "0":
                return False
            digits_started = True
        elif digits_started:
            return False
    return True


def main():
    print("Valid" if is_valid(input("Plate: ")) else "Invalid")


if __name__ == "__main__":
    main()