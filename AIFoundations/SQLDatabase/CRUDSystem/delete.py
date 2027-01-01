from connection import get_connection

def delete_student(student_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            DELETE FROM students
            WHERE student_id = %s
        """

        cursor.execute(query, (student_id,))
        connection.commit()

        if cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    except Exception as error:
        connection.rollback()
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()

delete_student(7)  