def albam_decrypt(ciphertext):#כותרת הפעולה
    key = "abcdefghigklmnopqrstuvwxyz"#כל האותיות בשפה
    ciphertext = ciphertext.lower()#הקטנת כל האותיות במילה שהמשתמש הכניס
    plaintext=''#יצירת מילה ריקה שבה הולכים להכניס את האותיות בשיטת ההצפנה
    for char in ciphertext:#לולאה שרצה כמספר האותיות שהמשתמש הכניס
        if char.isalpha():#בדיקה האם האותיות מהשפה
          charindex = key.index(char)#מציאת מקום של האות באלף-בית
          charindex= (charindex+13)%26#שיטת ההצפנה של אל"בם 
          plaintext += key[charindex]#הכנסת האות המוצפנת למילה החדשה המילה הריקה ואז היא גדלה תמיד באות אחת עד שנגמרות האותיות והלולאה נפסקת
        else:
            plaintext += char#אם האות לא מהשפה אז רק מתקדמים כלומר מעתיק את האות/הרווח/הסימן כמו שהוא
    return plaintext#החזרת האות המוצפנת

ciphertext = input("Please enter the encrypted message:")# קליטת הודעה מהמשתמש
plaintext = albam_decrypt(ciphertext)# פענוח הודעה בשיטת אלבמ
print("Plaintext:"+ plaintext)# הדפסת המילה המוצפנת
