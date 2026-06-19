import pandas as pd

# יצירת DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'San Francisco', 'Los Angeles'],
    'Salary': [70000, 80000, 90000]
}
df = pd.DataFrame(data)

# מידע על ה-DataFrame
print(df.info())
print(df.describe())

# גישה ושינוי נתונים
print(df['Name'])  # גישה לעמודה
df['Salary'] = df['Salary'] * 1.1  # עדכון עמודה

# סינון ומיון
filtered_df = df[df['Age'] > 30]
sorted_df = df.sort_values(by='Salary', ascending=False)

print(filtered_df)
print(sorted_df)
