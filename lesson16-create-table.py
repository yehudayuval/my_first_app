import mysql.connector
mydb = mysql.connector.connect(
            user='u8xdapydmq3bnaza',
            password='F34BaCxmTVYhR2qqfMAe',
            host='bry4sdpl49p9rmzbcrca-mysql.services.clever-cloud.com',
            database='bry4sdpl49p9rmzbcrca',
            port='3306')
mycursor = mydb.cursor()
mycursor.execute("CREATE TABLE IF NOT EXISTS  customers (id INT PRIMARY KEY,name VARCHAR(255), address VARCHAR(255))")
print("Table created or already exists")
