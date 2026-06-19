import mysql.connector

mydb = mysql.connector.connect(
            user='u8xdapydmq3bnaza',
            password='F34BaCxmTVYhR2qqfMAe',
            host='bry4sdpl49p9rmzbcrca-mysql.services.clever-cloud.com',
            database='bry4sdpl49p9rmzbcrca',
            port='3306')

mycursor = mydb.cursor()

sql = "INSERT INTO customers (id, name, address) VALUES (%s, %s, %s)"
val = (1,"John", "Highway 21")
mycursor.execute(sql, val)

mydb.commit()

print(mycursor.rowcount, "record inserted.")
