def modular_multiplication(text, key):
    encrypted_text = ''.join(chr((ord(char) - 97) * key % 26 + 97) if char.isalpha() else char for char in text)
    return encrypted_text

text = input("Please enter the text to be encrypted").lower()
key = int(input("Please enter the encryption key"))

encrypted_text = modular_multiplication(text, key)
print("The encrypted text is :", encrypted_text)
