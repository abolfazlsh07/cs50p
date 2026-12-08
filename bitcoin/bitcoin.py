import sys
from decimal import Decimal, InvalidOperation

import requests


API_URL = "https://api.coindesk.com/v1/bpi/currentprice.json"


def get_price():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    # Decimal keeps the final currency calculation precise.
    return Decimal(str(response.json()["bpi"]["USD"]["rate_float"]))


def main():
    try:
        amount = Decimal(input("How many bitcoins? "))
        if amount < 0:
            raise ValueError
        total = amount * get_price()
    except (InvalidOperation, ValueError, requests.RequestException, KeyError) as error:
        print(f"Error: {error or 'enter a valid non-negative amount'}", file=sys.stderr)
        sys.exit(1)
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()