def convert(fraction):
    numerator, denominator = fraction.split("/")
    x, y = int(numerator), int(denominator)
    # Validate the fraction before calculating its percentage.
    if y == 0:
        raise ZeroDivisionError
    if x < 0 or y < 0 or x > y:
        raise ValueError
    return round(x / y * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


def main():
    while True:
        try:
            print(gauge(convert(input("Fraction: "))))
            break
        except (ValueError, ZeroDivisionError):
            continue


if __name__ == "__main__":
    main()