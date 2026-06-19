import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("דאשבורד ציונים בית ספרי")

# 1. יצירת נתונים מדומים (במציאות זה יגיע מקובץ CSV או בסיס נתונים)
data = {
    'שם התלמיד': ['רועי', 'מיכל', 'דנה', 'יוסי', 'אבי', 'שירה'],
    'כיתה': ['י-1', 'י-1', 'י-2', 'י-2', 'י-1', 'י-2'],
    'ציון': [85, 92, 78, 95, 60, 88]
}
df = pd.DataFrame(data)

# 2. הוספת תפריט צד (Sidebar) לבחירת הכיתה
st.sidebar.header("הגדרות סינון")
classes = df['כיתה'].unique()
selected_class = st.sidebar.selectbox("בחר כיתה להצגה:", classes)

# 3. סינון הנתונים לפי בחירת המורה
filtered_df = df[df['כיתה'] == selected_class]

# 4. הצגת הטבלה במסך
st.subheader(f"ציוני כיתה {selected_class}")
st.dataframe(filtered_df)

# 5. יצירת גרף ממוצעים והצגתו באפליקציה
st.subheader("התפלגות הציונים")
fig, ax = plt.subplots()
ax.bar(filtered_df['שם התלמיד'], filtered_df['ציון'], color='skyblue')
ax.set_ylabel("ציון")
ax.set_ylim(0, 100)

# פקודת הקסם שמציגה גרפיקה של matplotlib ב-Streamlit
st.pyplot(fig)

st.divider() # קו הפרדה ויזואלי

st.header("🤖 עוזר הוראה אישי (AI)")
st.write("שאל אותי שאלות על בניית מערכי שיעור או ניהול כיתה!")

# ניהול היסטוריית הצ'אט בזיכרון של האפליקציה (Session State)
if "messages" not in st.session_state:
    st.session_state.messages = []

# הצגת ההיסטוריה על המסך
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# תיבת קלט בתחתית המסך
user_input = st.chat_input("כתוב את שאלתך כאן...")

if user_input:
    # 1. הצגת ושמירת שאלת המשתמש
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # 2. הדמיית תשובה של מודל שפה (כאן הסטודנטים יכניסו את קוד ה-API שלהם בעתיד)
    bot_response = f"תשובה מעוזר ההוראה: קיבלתי את בקשתך בנושא '{user_input}'. מומלץ לשלב עבודת צוות בפעילות זו."
    
    # 3. הצגת ושמירת תשובת הבוט
    with st.chat_message("assistant"):
        st.write(bot_response)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})

