import mysql.connector as MyCon

mydb = MyCon.connect(
    host="localhost",
    user="root",
    password="",
    database="python_db"
)
print(mydb, "Connected to MySQL database 'python_db' successfully!")

mycursor = mydb.cursor()

# Create a new table named "paths" with columns "id", "path", and "description"
mycursor.execute("CREATE TABLE Employee (RollNo int, Ename varchar(255))")
print("Table 'Employee' created successfully!")