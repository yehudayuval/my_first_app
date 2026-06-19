import pandas as pd

# קריאת קובץ הציונים
df = pd.read_csv('high_school_marks.csv')

#  claulate avarege in math by class
class_math_avg = df.groupby('Class')['Math_Grade'].mean()
print(class_math_avg)


print('\n\n\n\n')
# שליפת מספר עמודות (מחזיר DataFrame חדש קטן יותר)

subject_avg = df.groupby('Class')[['Math_Grade', 'English_Grade', 'Hebrew_Grade']].mean()
print(subject_avg)

