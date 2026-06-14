import mysql.connector as MyCon

mydb = MyCon.connect(
    host="localhost",
    user="root",
    password="",
    database="python_db"
)
print(mydb, "Connected to MySQL database 'python_db' successfully!")

mycursor = mydb.cursor()

# Insert data into the "Employee" table
mycursor.execute("INSERT INTO Employee (RollNo, Ename) VALUES (2, 'Bishal Rijal')")
mydb.commit()
print("Data inserted into 'Employee' table successfully!")