def modular_multiplication(text, key, n):
    encrypted_text = ""  # משתנה לאחסון הטקסט המוצפן
    alphabet = "abcdefghijklmnopqrstuvwxyz"  # אלפבית אנגלי
    for char in text:
        if char.isalpha():  # בדיקה אם התו הוא אות
            index = alphabet.index(char)  # מציאת המיקום של התו באלפבית
            encrypted_index = (index * key) % n  # חישוב המיקום המוצפן בשיטת הכפל המודולרי
            encrypted_char = alphabet[encrypted_index]  # המרה לתו מוצפן
            encrypted_text += encrypted_char  # הוספת התו המוצפן למשתנה
        else:
            encrypted_text += char  # אם התו הוא לא אות, המשתנה נשאר כמו שהוא
    return encrypted_text  # החזרת הטקסט המוצפן

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        gcd, x, y = extended_gcd(b % a, a)
        return gcd, y - (b // a) * x, x

def modular_inverse(a, n):
    gcd, x, _ = extended_gcd(a, n)
    if gcd == 1:
        return (x % n + n) % n  # הופכי מודולרי חייב להיות חיובי
    else:
        raise ValueError("The modular inverse does not exist.")  # אם אין הופכי, יש הודעת שגיאה

key = int(input("Enter a key:"))  # הזנת המפתח שנרצה למצוא לו הופכי
n = 26  # גודל המרחב (אורך האלפבית)
inverse = modular_inverse(key, n)  # חישוב הופכי
word = input("Enter the encrypted string:")  # קליטת המילה המוצפנת מהמשתמש
encrypted_word = modular_multiplication(word, inverse, n)  # הצפנת המילה
print("Encrypted string :", encrypted_word)  # הדפסת המילה המוצפ