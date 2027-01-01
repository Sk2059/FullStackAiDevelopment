CREATE DATABASE join_practice;

USE join_practice;

CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    age INT,
    city VARCHAR(100)
);

CREATE TABLE courses (
    course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    duration VARCHAR(50),
    student_id INT,

    FOREIGN KEY (student_id)
    REFERENCES students(student_id)
);

INSERT INTO students (name, email, age, city)
VALUES
('Sabin', 'sabin@gmail.com', 24, 'Biratnagar'),
('Ram', 'ram@gmail.com', 22, 'Kathmandu'),
('Sita', 'sita@gmail.com', 21, 'Pokhara'),
('Hari', 'hari@gmail.com', 23, 'Itahari'),
('Gita', 'gita@gmail.com', 22, 'Dharan'),
('Amit', 'amit@gmail.com', 25, 'Janakpur');

INSERT INTO courses (course_name, duration, student_id)
VALUES
('Python', '3 Months', 1),
('Machine Learning', '4 Months', 1),
('SQL', '2 Months', 2),
('Web Development', '5 Months', 2),
('Data Science', '6 Months', 3),
('Python', '3 Months', 4),
('AI Engineering', '6 Months', 4),
('Deep Learning', '4 Months', 5);

SELECT * FROM students;
SELECT * FROM courses;

SELECT
    students.name,
    courses.course_name
FROM students
INNER JOIN courses
ON students.student_id = courses.student_id;


SELECT
    students.name,
    courses.course_name
FROM students
LEFT JOIN courses
ON students.student_id = courses.student_id;

SELECT
    students.name,
    courses.course_name
FROM students
RIGHT JOIN courses
ON students.student_id = courses.student_id;

SELECT students.*
FROM students
LEFT JOIN courses
ON students.student_id = courses.student_id
WHERE courses.course_id IS NULL;

SELECT
    students.name,
    COUNT(courses.course_id) AS total_courses
FROM students
LEFT JOIN courses
ON students.student_id = courses.student_id
GROUP BY students.student_id, students.name;
