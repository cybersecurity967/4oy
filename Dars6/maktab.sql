SHOW DATABASES;


-- CREATE DATABASE  maktab;


USE maktab;


CREATE TABLE students_db(
    id INT AUTO_INCREMENT PRIMARY KEY, 
    name VARCHAR(50) NOT NULL,
    age INT,
    score INT,
    group_id INT
);


SELECT * FROM students_db;
INSERT INTO students_db(name,age,score,group_id)
VALUES
('Ali', 23, 90, 1),
('Qobil', 21, 80, 2),
('Javohir', 19, 70, 3),
('Sardor', 17, 60, 4),
('Shahzod', 15, 50, 5);


UPDATE students_db SET score = 34 WHERE name = 'Qobil';


UPDATE students_db SET age = 15 WHERE name = 'Sardor';


UPDATE students_db SET score = 100 WHERE name = 'Ali';


SELECT * FROM students_db;


DELETE FROM students_db WHERE id = 1;


SELECT group_id, COUNT(*) AS student_count
FROM students_db
GROUP BY group_id;


SELECT age, AVG(age) AS average_age
FROM students_db
GROUP BY age;