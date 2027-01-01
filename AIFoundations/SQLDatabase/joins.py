import os 
from dotenv import load_dotenv
import mysql.connector

load_dotenv()

connection = mysql.connector.connect(
    host=os.environ["MYSQL_HOST"],
    user=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    database="join_practice",
)

cursor = connection.cursor()

query = """
SELECT
    students.name,
    courses.course_name
FROM students
LEFT JOIN courses
ON students.student_id = courses.student_id
"""

cursor.execute(query)

results = cursor.fetchall()

for row in results:
    print(
        f"Student: {row['name']} | "
        f"Course: {row['course_name']}"
    )

cursor.close()
connection.close()