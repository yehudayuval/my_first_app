def modular_multiplication(text, key, n):
    decrypted_text = ''.join(chr((ord(char) - 97) * key % n + 97) if char.isalpha()
    else 
    char for char in text)
    return decrypted_text

ciphertext = input("Please enter the encrypted string you want to decrypt: ")
key = int(input("Please enter the decryption key: "))
n = 26  # גודל המרחב (במקרה זה, גודל האלפבית באנגלית)

decrypted_text = modular_multiplication(ciphertext, key, n)
print("המחרוזת המפוענחת היא:", decrypted_text)
