PRICE = 50
COINS = (25, 10, 5)


def main():
    amount_due = PRICE
    while amount_due > 0:
        print(f"Amount Due: {amount_due}")
        try:
            coin = int(input("Insert Coin: "))
        except ValueError:
            continue
        if coin in COINS:
            # Ignore unsupported coins and subtract only accepted denominations.
            amount_due -= coin
    print(f"Change Owed: {abs(amount_due)}")


if __name__ == "__main__":
    main()