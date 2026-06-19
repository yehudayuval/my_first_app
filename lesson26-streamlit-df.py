import streamlit as st
import pandas as pd

# הגדרת כותרת ראשית לאפליקציה
st.title("בדיקת פקודות שונות בספריית Streamlit")

marks=pd.read_csv("grades.csv")

st.dataframe(marks)
