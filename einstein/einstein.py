C = 300_000_000


def energy(mass):
    # Einstein's equation uses the speed of light in meters per second.
    return mass * C**2


def main():
    try:
        mass = int(input("m: "))
        if mass < 0:
            raise ValueError
    except ValueError:
        print("Please enter a non-negative whole number.")
        return
    print(f"E: {energy(mass)}")


if __name__ == "__main__":
    main()