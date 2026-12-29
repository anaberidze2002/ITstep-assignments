DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS students;

CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    age INTEGER,
    city VARCHAR(50),
    enrolled BOOLEAN DEFAULT TRUE
);

CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    instructor VARCHAR(100),
    credits INTEGER,
    price NUMERIC(8,2)
);

CREATE TABLE enrollments (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id),
    course_id INTEGER REFERENCES courses(id),
    enrollment_date DATE,
    grade NUMERIC(4,1)
);

INSERT INTO students (name, email, age, city, enrolled)
VALUES
('Nika Beridze', 'nika@gmail.com', 20, 'Tbilisi', TRUE),
('Ana Kapanadze', 'ana@gmail.com', 22, 'Kutaisi', TRUE),
('Giorgi Lomidze', 'giorgi@gmail.com', 19, 'Batumi', TRUE),
('Mariam Gelashvili', 'mariam@gmail.com', 21, 'Tbilisi', TRUE),
('David Maisuradze', 'david@gmail.com', 24, 'Rustavi', FALSE),
('Tako Chikovani', 'tako@gmail.com', 20, 'Kutaisi', TRUE),
('Luka Dvali', 'luka@gmail.com', 23, 'Gori', TRUE),
('Elene Japaridze', 'elene@gmail.com', 18, 'Batumi', TRUE);

INSERT INTO courses (title, instructor, credits, price)
VALUES
('Database Management', 'Dr. Smith', 6, 450.00),
('Python Programming', 'Dr. Brown', 5, 500.00),
('Financial Management', 'Dr. Wilson', 6, 400.00),
('Marketing', 'Dr. Davis', 4, 350.00),
('Data Structures', 'Dr. Smith', 5, 550.00),
('Business Analytics', 'Dr. Johnson', 6, 600.00),
('Web Development', 'Dr. Brown', 5, 480.00);

INSERT INTO enrollments (student_id, course_id, enrollment_date, grade)
VALUES
(1, 1, '2026-09-01', 95),
(1, 2, '2026-09-02', 88),
(2, 1, '2026-09-01', 91),
(2, 3, '2026-09-03', 85),
(3, 2, '2026-09-02', 78),
(3, 4, '2026-09-04', 82),
(4, 1, '2026-09-05', 97),
(4, 5, '2026-09-06', 90),
(5, 3, '2026-09-03', 75),
(6, 4, '2026-09-07', 89),
(7, 2, '2026-09-08', 93);

-- 1. ყველა სტუდენტი
SELECT * FROM students;

-- 2. სტუდენტების სახელი და ელფოსტა
SELECT name, email FROM students;

-- 3. 20 წელზე უფროსი სტუდენტები
SELECT * FROM students WHERE age > 20;

-- 4. Tbilisi-ში მცხოვრები სტუდენტები
SELECT * FROM students WHERE city = 'Tbilisi';

-- 5. სტუდენტები, რომელთა სახელი იწყება A ასოზე
SELECT * FROM students WHERE name LIKE 'A%';

-- 6. სტუდენტები, რომელთა ელფოსტა შეიცავს gmail-ს
SELECT * FROM students WHERE email LIKE '%gmail%';

-- 7. სტუდენტები ასაკის კლებადობით
SELECT * FROM students ORDER BY age DESC;

-- 8. სამი ყველაზე ახალგაზრდა სტუდენტი
SELECT * FROM students ORDER BY age ASC LIMIT 3;

-- 9. აქტიური სტუდენტები Kutaisi-დან
SELECT * FROM students
WHERE enrolled = TRUE AND city = 'Kutaisi';

-- 10. კურსები, რომელთა ფასი 450-ზე მეტია
SELECT * FROM courses WHERE price > 450;

-- 11. ახალი სტუდენტის დამატება
INSERT INTO students (name, email, age, city, enrolled)
VALUES ('Saba Giorgadze', 'saba@gmail.com', 22, 'Kutaisi', TRUE);

-- 12. ახალი კურსის დამატება
INSERT INTO courses (title, instructor, credits, price)
VALUES ('Artificial Intelligence', 'Dr. Brown', 6, 700);

-- 13. Nika Beridze-ს ასაკის შეცვლა
UPDATE students SET age = 21 WHERE name = 'Nika Beridze';

-- 14. 450 ლარზე იაფი კურსების ფასის 10%-ით გაზრდა
UPDATE courses SET price = price * 1.10 WHERE price < 450;

-- 15. David Maisuradze-ს აქტიურ სტუდენტად მონიშვნა
UPDATE students SET enrolled = TRUE WHERE name = 'David Maisuradze';

-- 16. სტუდენტის ID 8-ის შემოწმება და წაშლა
-- ჯერ ვშლით მასთან დაკავშირებულ ჩარიცხვებს.
DELETE FROM enrollments WHERE student_id = 8;
DELETE FROM students WHERE id = 8;

-- 17. კურსის ID 7-ის შემოწმება და წაშლა
-- ჯერ ვშლით მასთან დაკავშირებულ ჩარიცხვებს.
DELETE FROM enrollments WHERE course_id = 7;
DELETE FROM courses WHERE id = 7;

-- 18. სტუდენტების სახელები და არჩეული კურსები
SELECT s.name, c.title
FROM students s
INNER JOIN enrollments e ON s.id = e.student_id
INNER JOIN courses c ON c.id = e.course_id;

-- 19. ყველა სტუდენტი, მათ შორის კურსის არმქონე სტუდენტები
SELECT s.name, c.title
FROM students s
LEFT JOIN enrollments e ON s.id = e.student_id
LEFT JOIN courses c ON c.id = e.course_id;

-- 20. ყველა კურსი, მათ შორის სტუდენტის არმქონე კურსები
SELECT s.name, c.title
FROM enrollments e
RIGHT JOIN courses c ON e.course_id = c.id
LEFT JOIN students s ON e.student_id = s.id;

-- 21. ყველა სტუდენტი და ყველა კურსი
SELECT s.name, c.title
FROM students s
FULL OUTER JOIN enrollments e ON s.id = e.student_id
FULL OUTER JOIN courses c ON e.course_id = c.id;

-- 22. სტუდენტი, კურსი, ლექტორი, ჩარიცხვის თარიღი და ქულა
SELECT s.name, c.title, c.instructor, e.enrollment_date, e.grade
FROM students s
JOIN enrollments e ON s.id = e.student_id
JOIN courses c ON c.id = e.course_id;

-- 23. Python Programming-ზე ჩარიცხული სტუდენტები
SELECT s.name
FROM students s
JOIN enrollments e ON s.id = e.student_id
JOIN courses c ON c.id = e.course_id
WHERE c.title = 'Python Programming';

-- 24. ყველა კურსი და ჩარიცხული სტუდენტების რაოდენობა
SELECT c.title, COUNT(e.student_id) AS student_count
FROM courses c
LEFT JOIN enrollments e ON c.id = e.course_id
GROUP BY c.id, c.title;

