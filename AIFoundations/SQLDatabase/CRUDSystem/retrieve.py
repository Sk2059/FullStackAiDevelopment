from connection import get_connection

def get_all_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM students")

        students = cursor.fetchall()

        for student in students:
            print(student)

        return students

    finally:
        cursor.close()
        connection.close()

#call the function to retrieve all students
# get_all_students()

def get_student_by_id(student_id):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT * FROM students
            WHERE student_id = %s
        """

        cursor.execute(query, (student_id,))

        student = cursor.fetchone()
        print(student)
        return student

    finally:
        cursor.close()
        connection.close()

#call the function to retrieve a student by ID
get_student_by_id(1)