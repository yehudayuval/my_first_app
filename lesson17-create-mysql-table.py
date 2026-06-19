import mysql.connector # חובה להתקין: pip install mysql-connector-python

def create_db_table():
    try:
        # הגדרת פרטי ההתחברות (מתוך לוח הבקרה של Clever Cloud)
        config = {
            'user': 'u8xdapydmq3bnaza',
            'password': 'F34BaCxmTVYhR2qqfMAe',
            'host': 'bry4sdpl49p9rmzbcrca-mysql.services.clever-cloud.com',
            'database': 'bry4sdpl49p9rmzbcrca',
            'port': '3306'
        }

        # יצירת החיבור
        conn = mysql.connector.connect(**config) # הכוכביות פורסות את המילון
        cursor = conn.cursor()

        # פקודת ה-SQL ליצירת הטבלה
        query = """
        CREATE TABLE IF NOT EXISTS students (
            s_id INT PRIMARY KEY,
            s_name VARCHAR(50) NOT NULL
        )
        """
        
        cursor.execute(query)
        print("Table 'students' was created successfully!")

        # סגירת החיבור
        cursor.close()
        conn.close()

    except mysql.connector.Error as err:
        print(f"Error: {err}")

if __name__ == "__main__": # מאפשר ליבא את התוכנית משנה ללא הרצת התוכנית הראשית
    create_db_table()
