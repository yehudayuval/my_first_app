def mul_enco(text, key):#כותרת הפעולה
    abc = "abcdefghijklmnopqrstuvwxyz" # אותיות אנגליות
    enc_text = "" # יצירת משתנה עם מילה ריקה עם טקסט ריק
    text=text.lower()#הקטנת כל האותיות במילה שהמשתמש הכניס
    for letter in text: # כל תו בטקסט
        if letter.isalpha(): # רק אותיות אנגליות
          num_letter = (abc.index(letter) * key) % 26#שיטת ההצפנה של כפל מודולרי
          enc_text += abc[num_letter]#הכנסת האות המוצפנת למילה החדשה המילה הריקה ואזה היא גדלה תמיד באות אחת עד שנגמרות האותיות והלולאה נפסקת
        else:
           enc_text += letter#אם האות לא מהשפה אז רק מתקדמים כלומר מעתיק את האות/הרווח/הסימן כמו שהוא
    return enc_text#החזרת האות המוצפנת


def extended_gcd(a, b):#כותרת הפעולה
    if a == 0:
        return b, 0, 1
    else:
        gcd, x, y = extended_gcd(b % a, a)
        return gcd, y - (b // a) * x, x

def modular_inverse(a, n):
    gcd, x, _ = extended_gcd(a, n)
    if gcd == 1:
        return (x % n + n) % n
    else:
        return ValueError("The modular inverse does not exist.")#אם אין הופכי אז הוא כותב שאין


a = int(input("Enter a key:"))#הכנסת מפתח שרוצים למצוא לו הופכי
n = 26  # מודולוס
inverse = modular_inverse(a, n)#מועבר לפעולה שמוצאת הופכי
word = input("Enter a word:")# קליטת הודעה מהמשתמש
enc_msg = mul_enco(word, inverse)#פעולה המצפינה בכפל מודולרי לפי מפתח
print(enc_msg)#המילה המפוענחת

