import pandas as pd

# טעינת גיליון הציונים (נניח קובץ CSV שהורדנו ממערכת ניהול בית הספר)
df = pd.read_csv('high_school_marks.csv')

# הצגת 5 השורות הראשונות כדי להבין את מבנה הנתונים
print(df.head())

# שורות רווח להבדל בין המידע
print('\n\n\n\n')

# הצגת מידע על הנתונים
print(df.info())
