
import mysql.connector

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="**********",
    database="retail_db"
)

if connection.is_connected():
    print("MySQL Connected Successfully!")

# Close connection
connection.close()
