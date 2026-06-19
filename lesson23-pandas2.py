import pandas as pd

# טעינת גיליון הציונים (נניח קובץ CSV שהורדנו ממערכת ניהול בית הספר)
df = pd.read_csv('high_school_marks.csv')

# שליפת עמודה אחת (מחזיר סדרה - Series)
math_grades = df['Math_Grade']
print(math_grades)

print('\n\n\n\n')
# שליפת מספר עמודות (מחזיר DataFrame חדש קטן יותר)
grades_only = df[['Math_Grade', 'English_Grade', 'Hebrew_Grade']]
print(grades_only)

