def vigenere_decrypt(text, key):  #פונקצית פענוח

  decrypted_text = ""  # משתנה לאחסון הטקסט המפוענח
  key_length = len(key)  # אורך מפתח ההצפנה
  key_index = 0  # משתנה עזר לבחירת התו ממפתח ההצפנה

  for char in text:  # לולאה שעוברת על כל תו בטקסט המוצפן
    if char.isalpha():  # בדיקה אם התו הוא אות
      char_upper = char.upper()  # המרת התו לאות גדולה
      key_char = key[key_index].upper()  # בחירת התו המתאים ממפתח ההצפנה
      shift = ord(key_char) - ord(
        'A')  # חישוב ההזזה המתאימה בהתאם למפתח ההצפנה
      decrypted_char = chr((ord(char_upper) - ord('A') - shift) % 26 +
                           ord('A'))  # פענוח התו הנוכחי
      decrypted_text += decrypted_char  # הוספת התו המפוענח לטקסט המפוענח

      key_index = (key_index + 1) % key_length  # עידכון המיקום במפתח ההצפנה
    else:
      decrypted_text += char  # הוספת התו המקורי לטקסט המפוענח

  return decrypted_text  # החזרת הטקסט המפוענח


encrypted_text = input("encrypted text:")  # קליטת הטקסט המוצפן מהמשתמש
encryption_key = input("encryption key:")  # קליטת מפתח ההצפנה מהמשתמש
decrypted_text = vigenere_decrypt(
  encrypted_text, encryption_key)  # פענוח הטקסט באמצעות הפונקציה
print("Decrypted text:", decrypted_text)  # הדפסת הטקסט המפוענח
