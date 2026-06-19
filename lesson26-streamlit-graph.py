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
