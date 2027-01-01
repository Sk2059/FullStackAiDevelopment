import pytest
from CodeSource.crudDatabase import (
    get_all_students,
    get_student_by_id,
    add_student,
    update_student,
    delete_student,
    get_by_course,
)
# we can use pytest fixtures to set up and tear down test data if needed, but for simplicity, we will directly test the functions here.

def test_get_all_student():
    students = get_all_students()
    assert isinstance(students, list)
    assert len(students) > 0

def test_get_student_by_id():
    student = get_student_by_id(1)
    assert student["id"] == 1
    assert student["name"] == "Sabinam"

def test_add_student():
    new_student = {
        "id": 6,
        "name": "Ramesh",
        "age": 25,
        "course": "BSc CSIT",
        "email": "ramesh@example.com",
        "marks": 88,
        "is_active": True
    }
    result = add_student(new_student)
    assert result is True

def test_update_student():
    updated_info = {"marks": 80, "is_active": False}
    result = update_student(2, updated_info)
    assert result is True
    student = get_student_by_id(2)
    assert student["marks"] == 80
    assert student["is_active"] is False

def test_delete_student():
    result = delete_student(4)
    assert result is True
    student = get_student_by_id(4)
    assert student is None

def test_get_by_course():
    course_name = "BSc CSIT"
    students_in_course = get_by_course(course_name)
    assert isinstance(students_in_course, list)
    for student in students_in_course:
        assert student["course"] == course_name