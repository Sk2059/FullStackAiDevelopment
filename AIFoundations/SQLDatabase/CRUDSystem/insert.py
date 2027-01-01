
from connection import get_connection

def add_student(name, email, age, city):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email, age, city)
        VALUES (%s, %s, %s, %s)
    """
    values = (name, email, age, city)

    try:
        cursor.execute(query, values)
        connection.commit()

        print("Student added successfully!")
        print("Student ID:", cursor.lastrowid)

    except Exception as error:
        connection.rollback()
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()

add_student(
    "Anish",
    "anish@gmail.com",
    23,
    "Biratnagar"
)