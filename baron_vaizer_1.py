def vigenere_encrypt(text, key):#שם הפונקציה
    encrypted_text = ""#טקסט מוצפן
    key_length = len(key)#מפתח ההצפנה
    key_index = 0#משתנה עזר לבחירת האות

    for char in text:#לולאה שמצפינה
        if char.isalpha():#בדיקה שזה אות
            char_upper = char.upper()#הפיכה לאות גדולה
            key_char = key[key_index].upper()# בחירת התו המתאים ממפתח ההצפנה
            shift = ord(key_char) - ord('A') # חישוב ההזזה המתאימה בהתאם למפתח ההצפנה
            encrypted_char = chr((ord(char_upper) - ord('A') + shift) % 26 + ord('A')) # הצפנת התו הנוכחי
            encrypted_text += encrypted_char# הוספת התו המוצפן לטקסט המוצפן

            key_index = (key_index + 1) % key_length# עידכון המיקום במפתח ההצפנה
        else:
            encrypted_text += char# הוספת התו המקורי לטקסט המוצפן

    return encrypted_text# החזרת הטקסט המוצפן
    
text_to_encrypt = input("text to encrypt:")  # קליטת הטקסט להצפנה מהמשתמש
encryption_key = input("encryption key:")  # קליטת מפתח ההצפנה מהמשתמש
encrypted_text = vigenere_encrypt(text_to_encrypt, encryption_key)  # הצפנת הטקסט באמצעות הפונקציה
print("Encrypted text:", encrypted_text)  # הדפסת הטקסט המוצפן
