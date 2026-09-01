def alphabet_position(text):
    new_string = ""
    for letters in text.lower():
        if letters.isalpha():
            new_string += str(ord(letters) - ord("a")) + " "
        else:
            new_string += str(letters)
    return new_string.strip()

print(alphabet_position("It's that kind of misery"))

