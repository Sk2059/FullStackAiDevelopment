from .MockDatabase.database import students

def get_all_students():
    print("Fetching all students...")
    print(f"Total students: {len(students)}")
    return students

# get_all_students()

def get_student_by_id(student_id):
    for student in students:
        if student["id"] == student_id:
            print(f"Student found: {student}")
            return student 
    print("Student not found")
    return None

# get_student_by_id(3)

def add_student(student):
    if get_student_by_id(student["id"]):
        print("Student with this ID already exists.")
        return False
    students.append(student)
    print(f"Student added: {student}")
    return True

# add_student({
#     "id": 6,
#     "name": "Ramesh",
#     "age": 25,
#     "course": "BSc CSIT",
#     "email": "ramesh@example.com",
#     "marks": 88,
#     "is_active": True
# })

def update_student(student_id, updated_info):
    student = get_student_by_id(student_id)
    if student:
        student.update(updated_info)
        print(f"Student updated: {student}")
        return True
    print("Student not found")
    return False

# update_student(2, {"marks": 80, "is_active": False})

def delete_student(student_id):
    student = get_student_by_id(student_id)
    if student:
        students.remove(student)
        print(f"Student deleted: {student}")
        return True
    print("Student not found")
    return False

# delete_student(4)

def get_by_course(course_name):
    filtered_students = [student for student in students if student["course"] == course_name]
    print(f"Students enrolled in {course_name}: {filtered_students}")
    return filtered_students

# get_by_course("BSc CSIT")
