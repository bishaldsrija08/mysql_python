import mysql.connector as MyCon

mydb = MyCon.connect(
    host="localhost",
    user="root",
    password=""
)

print(mydb, "Connected to MySQL database successfully!")