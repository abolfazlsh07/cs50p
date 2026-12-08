def main():
    expression = input("Expression: ").split()
    if len(expression) != 3:
        raise ValueError("Enter an expression in the form x operator y")
    x, operator, y = expression
    left, right = float(x), float(y)
    # Map each supported operator to its calculation.
    operations = {
        "+": lambda: left + right,
        "-": lambda: left - right,
        "*": lambda: left * right,
        "/": lambda: left / right,
    }
    if operator not in operations:
        raise ValueError("Unsupported operator")
    print(f"{operations[operator]():.1f}")


if __name__ == "__main__":
    main()