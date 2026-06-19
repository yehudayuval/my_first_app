import httpx
from google import genai

# ==========================================
# טריק ה-Monkey Patching לעקיפת חסימות רשת
# ==========================================
original_init = httpx.Client.__init__

def patched_init(self, *args, **kwargs):
    # אנחנו מזריקים בכוח את ההוראה לא לאמת תעודות SSL
    kwargs['verify'] = False 
    original_init(self, *args, **kwargs)

# מחליפים את הפונקציה המקורית בפונקציה ה"נגועה" שלנו
httpx.Client.__init__ = patched_init
# ==========================================


# מכאן, הקוד ממשיך רגיל לגמרי (ללא HttpOptions)
client = genai.Client(api_key="AIzaSyBCwj4FB3uCQrvEJRAZEC1A7cBLK7UVFvM")

database = {
    "מלגות": "הגשת בקשות למלגות הצטיינות תסתיים ב-15 ביוני. יש לפנות למיכל ממזכירות הסטודנטים.",
    "חניה": "סטודנטים להוראה זכאים לחניה חינם בחניון ג' בלבד בהצגת תעודת סטודנט.",
    "ספרייה": "הספרייה פתוחה בימים א-ה בין השעות 08:00 ל-20:00. ביום ו' עד 12:00."
}

def retrieve_info(user_query):
    for key, info in database.items():
        if key in user_query:
            return info
    return "אין לי מידע על כך."

print("ברוכים הבאים לבוט המכללה! (הקלידו 'יציאה' כדי לסיים)")

while True:
    user_question = input("\nסטודנט: ")
    if user_question == 'יציאה':
        break
        
    # שלב 1: שליפת מידע (Retrieval)
    relevant_context = retrieve_info(user_question)
    
    # שלב 2: בניית הפרומפט המועשר (Augmentation)
    # כאן קורה הקסם האמיתי!
    mega_prompt = f"""
    אתה עוזר וירטואלי אדיב של המכללה. 
    הנה המידע המדויק שנשלף ממסד הנתונים של המכללה:
    {relevant_context}
    
    השאלה של הסטודנט היא: {user_question}
    
    ענה על השאלה אך ורק בהתבסס על המידע שנשלף. אם כתוב "אין לי מידע", תתנצל ותגיד שאתה לא יודע.
    אל תמציא מידע שלא מופיע בטקסט שסיפקתי לך.
    """
    
    # שלב 3: הפקה וקבלת תשובה (Generation)
    response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=mega_prompt)
    
    print("בוט המכללה:", response.text)
