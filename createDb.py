import dbConnect

mycursor = dbConnect.mydb.cursor()

# Create a new database named "mydatabase"
mycursor.execute("CREATE DATABASE python_db")
print("Database 'python_db' created successfully!")