
use test1;

SHOW TABLES;

CREATE TABLE if not exists  students(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    age INT,
    course VARCHAR(50),
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

DESC students;

INSERT INTO students(name,age,course,description) VALUES
("Ali",23, "Nodejs", "Good boy"),
("Qobil", 21, "Foundation", "Good boy");

SELECT * FROM students;

DELETE FROM students WHERE age <= 17