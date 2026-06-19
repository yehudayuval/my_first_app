import pandas as pd

# קריאת קובץ הציונים
df = pd.read_csv('high_school_marks.csv')

math_marks=df[['First_Name','Last_Name','Class','Math_Grade','Math_Units']]
#  claulate avarege in math by class
excellent_students = math_marks[(math_marks['Math_Grade'] > 90) & (math_marks['Math_Units'] == 5)]
print(excellent_students)




