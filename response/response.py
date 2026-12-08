def main():
    text = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
    # Treat a hyphen as a word separator while ignoring capitalization.
    normalized = text.strip().lower().replace("-", " ")
    if normalized in {"42", "forty two"}:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()