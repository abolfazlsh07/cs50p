import re


def validate(ip):
    parts = ip.split(".")
    # An IPv4 address has four numeric octets, each in the inclusive range 0-255.
    return (
        len(parts) == 4
        and all(part.isdigit() for part in parts)
        and all(0 <= int(part) <= 255 for part in parts)
    )


def main():
    print("Valid" if validate(input("IPv4 Address: ")) else "Invalid")


if __name__ == "__main__":
    main()