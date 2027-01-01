import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

connection = mysql.connector.connect(
    host = os.environ["MYSQL_HOST"],
    user = os.environ["MYSQL_USER"],
    database = os.environ["MYSQL_DATABASE"],
    password = os.environ["MYSQL_PASSWORD"],
)

if connection.is_connected():
    print("Connected to MySQL database")

# cursor here is used to execute SQL queries and fetch results from the database
cursor = connection.cursor()

# execute a SQL query to select all records from the "users" table
# cursor.execute("SELECT * FROM users ")

cursor.execute("SELECT * FROM users WHERE id = 1")

# fetch all the results of the query and store them in a variable called "users"

# users = cursor.fetchall()

user = cursor.fetchone()
print(user)

# for user in users:
#     print(user)

cursor.close()
connection.close()
