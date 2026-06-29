def caesar_cypher(text, shift):
    for letters in text:
        if letters.isalpha():
            org_pos = ord(letters) - ord("a")
            new_pos=(org_pos)
        else:
            result+=letters
