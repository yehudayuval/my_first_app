import mysql.connector
mydb = mysql.connector.connect(
            user='u8xdapydmq3bnaza',
            password='F34BaCxmTVYhR2qqfMAe',
            host='bry4sdpl49p9rmzbcrca-mysql.services.clever-cloud.com',
            database='bry4sdpl49p9rmzbcrca',
            port='3306')
mycursor = mydb.cursor()
mycursor.execute("DELETE FROM customers WHERE `name` IS NOT NULL")
mydb.commit()# save changes in table
print("Table data delete -",mycursor.rowcount, "was deleted.")
