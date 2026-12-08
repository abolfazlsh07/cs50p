def is_valid(s):
    # Validate length, starting letters, and allowed characters first.
    if not 2 <= len(s) <= 6 or not s[:2].isalpha() or not s.isalnum():
        return False
    digit_seen = False
    for character in s[2:]:
        if character.isdigit():
            if not digit_seen and character == "0":
                return False
            digit_seen = True
        elif digit_seen:
            return False
    return True