import mysql.connector

mydb = mysql.connector.connect(
            user='u8xdapydmq3bnaza',
            password='F34BaCxmTVYhR2qqfMAe',
            host='bry4sdpl49p9rmzbcrca-mysql.services.clever-cloud.com',
            database='bry4sdpl49p9rmzbcrca',
            port='3306')

mycursor = mydb.cursor(buffered=True) # הגדרה זו מאפשרת לקרוא את כל המידע מייד

mycursor.execute("SELECT name FROM customers")

numberOfRow=mycursor.rowcount
print(numberOfRow)

for x in range(numberOfRow):
  	print(mycursor.fetchone())
