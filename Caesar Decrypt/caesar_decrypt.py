def caesar_decrypt(text, shift):
    result = ""
    for char in text.lower():
        if char.isalpha():
            result += chr((ord(char) - ord("a") - shift) % 26 + ord("a"))
        else:
            result += char
    return result

print(caesar_decrypt("hello bitches", 14))