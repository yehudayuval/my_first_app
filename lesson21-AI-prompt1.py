from google import genai

# 1. יצירת "לקוח" (Client) והזנת מפתח ה-API
# (בספרייה החדשה זה נעשה בשורה אחת אלגנטית)
client = genai.Client(api_key="AIzaSyBCwj4FB3uCQrvEJRAZEC1A7cBLK7UVFvM")

# 2. קבלת קלט מהמשתמש
user_question = input("שאל אותי משהו: ")

# 3. שליחת השאלה למודל דרך הלקוח
response = client.models.generate_content(
    model='gemini-2.5-flash', # שימוש במודל העדכני
    contents=user_question
)

# 4. הדפסת התשובה
print("\nתשובת המודל:")
print(response.text)
