from connection import get_connection

def update_student(student_id, name, email, age, city):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            UPDATE students
            SET name = %s,
                email = %s,
                age = %s,
                city = %s
            WHERE student_id = %s
        """

        values = (name, email, age, city, student_id)

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully!")
        else:
            print("Student not found or no changes made.")

    except Exception as error:
        connection.rollback()
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()

update_student(1, "Updated Name", "updated.email@example.com", 25, "Updated City")