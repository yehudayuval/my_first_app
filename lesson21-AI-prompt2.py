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

user_question = input("שאל אותי משהו: ")

response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=user_question
)

print("\nתשובת המודל:")
print(response.text)
