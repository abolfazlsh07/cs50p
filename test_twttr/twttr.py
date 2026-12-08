VOWELS = "aeiouAEIOU"


def shorten(word):
    # Keep consonants and punctuation in their original order.
    return "".join(character for character in word if character not in VOWELS)