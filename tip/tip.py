def dollars_to_float(d):
    return float(d.removeprefix("$"))


def percent_to_float(p):
    # Convert a displayed percentage such as "15%" to its decimal fraction.
    return float(p.removesuffix("%")) / 100


def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    print(f"Leave ${dollars * percent:.2f}")


if __name__ == "__main__":
    main()