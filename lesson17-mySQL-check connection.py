import mysql.connector # חובה להתקין: pip install mysql-connector-python

def create_db_table():
    try:
        # הגדרת פרטי ההתחברות (מתוך לוח הבקרה של Clever Cloud)

        # יצירת החיבור
        conn = mysql.connector.connect(
            user='u8xdapydmq3bnaza',
            password='F34BaCxmTVYhR2qqfMAe',
            host='bry4sdpl49p9rmzbcrca-mysql.services.clever-cloud.com',
            database='bry4sdpl49p9rmzbcrca',
            port='3306')
        print(conn)
        cursor = conn.cursor()

        # סגירת החיבור
        cursor.close()
        conn.close()

    except mysql.connector.Error as err:
        print(f"Error: {err}")

if __name__ == "__main__": # מאפשר ליבא את התוכנית משנה ללא הרצת התוכנית הראשית
    create_db_table()
