CREATE DATABASE ai_engineering;

USE ai_engineering;

CREATE TABLE users (
	id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    
INSERT INTO users (name,email)
VALUES 
('sabin','sabin@gmail.com'),
('Ram', 'ram@example.com'),
('Sita', 'sita@example.com');

SELECT * from users


