# import pytest
# from CodeSource.crudDatabase import (
#     get_student_by_id,
#     add_student,
#     delete_student
# )


# @pytest.fixture
# def students():
#     return [
#         {"id": 1, "name": "Sabinam", "marks": 85},
#         {"id": 2, "name": "Rahul", "marks": 76},
#         {"id": 3, "name": "Priya", "marks": 92}
#     ]


# def test_get_student(students):
#     student = get_student_by_id( students, 1)

#     assert student["name"] == "Sabinam"


# def test_add_student(students):
#     new_student = {
#         "id": 4,
#         "name": "Ram",
#         "marks": 80
#     }

#     add_student(students, new_student)

#     assert len(students) == 4


# def test_delete_student(students):
#     result = delete_student(students, 2)

#     assert result is True
#     assert len(students) == 2

#  used when we want to create a fixture that provides a specific set of data or objects for multiple test functions. Fixtures are useful for setting up a consistent testing environment and can help reduce code duplication in tests.