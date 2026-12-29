
CREATE TABLE university_registration_unf (
    student_id INTEGER,
    student_name VARCHAR(100),
    student_email VARCHAR(150),
    courses TEXT
);

INSERT INTO university_registration_unf
(student_id, student_name, student_email, courses)
VALUES
(1, 'Nika Beridze', 'nika@gmail.com',
 '101 - Math - Dr. Lomidze - Room 204; 102 - History - Dr. Beridze - Room 110'),
(2, 'Ana Kapanadze', 'ana@gmail.com',
 '101 - Math - Dr. Lomidze - Room 204; 104 - Python - Dr. Brown - Room 305'),
(3, 'Giorgi Lomidze', 'giorgi@gmail.com',
 '102 - History - Dr. Beridze - Room 110; 103 - Physics - Dr. Kapanadze - Room 210'),
(4, 'Mariam Gelashvili', 'mariam@gmail.com',
 '104 - Python - Dr. Brown - Room 305; 105 - Web Development - Dr. Brown - Room 305'),
(5, 'David Maisuradze', 'david@gmail.com',
 '101 - Math - Dr. Lomidze - Room 204');

-- 1. პირველი ნორმალური ფორმა — 1NF

-- 1. registration_1nf ცხრილის შექმნა
CREATE TABLE registration_1nf (
    student_id INTEGER,
    student_name VARCHAR(100),
    student_email VARCHAR(150),
    course_id INTEGER,
    course_title VARCHAR(100),
    instructor_name VARCHAR(100),
    instructor_office VARCHAR(50),
    enrolled_on DATE,
    PRIMARY KEY (student_id, course_id)
);

-- 2. კურსების ცალკე ჩანაწერებად გადატანა
-- SPLIT_PART გამოყოფს კურსის ID-ს, სახელს, ლექტორს და ოთახს.
INSERT INTO registration_1nf (
    student_id, student_name, student_email, course_id,
    course_title, instructor_name, instructor_office, enrolled_on
)
SELECT
    u.student_id,
    u.student_name,
    u.student_email,
    SPLIT_PART(x.course, ' - ', 1)::INTEGER,
    SPLIT_PART(x.course, ' - ', 2),
    SPLIT_PART(x.course, ' - ', 3),
    SPLIT_PART(x.course, ' - ', 4),
    NULL
FROM university_registration_unf u
CROSS JOIN LATERAL
    REGEXP_SPLIT_TO_TABLE(u.courses, '; ') AS x(course);

-- 2. მეორე ნორმალური ფორმა — 2NF
-- 1. სტუდენტების ცხრილი
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    student_name VARCHAR(100),
    student_email VARCHAR(150)
);

-- სტუდენტების ინფორმაციის გადატანა
INSERT INTO students (id, student_name, student_email)
SELECT DISTINCT student_id, student_name, student_email
FROM registration_1nf;

-- 2. კურსების ცხრილი
CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    course_title VARCHAR(100),
    instructor_name VARCHAR(100),
    instructor_office VARCHAR(50)
);

-- კურსების ინფორმაციის გადატანა
INSERT INTO courses (id, course_title, instructor_name, instructor_office)
SELECT DISTINCT course_id, course_title, instructor_name, instructor_office
FROM registration_1nf;

-- 3. ჩარიცხვების ცხრილი
CREATE TABLE enrollments (
    student_id INTEGER,
    course_id INTEGER,
    enrolled_on DATE,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);

-- ჩარიცხვების ინფორმაციის გადატანა
INSERT INTO enrollments (student_id, course_id, enrolled_on)
SELECT student_id, course_id, enrolled_on
FROM registration_1nf;

-- 3. მესამე ნორმალური ფორმა — 3NF

-- 1. ლექტორების ცხრილის შექმნა
CREATE TABLE instructors (
    id SERIAL PRIMARY KEY,
    instructor_name VARCHAR(100) UNIQUE,
    instructor_office VARCHAR(50)
);

-- 2. ლექტორების ინფორმაციის გადატანა
INSERT INTO instructors (instructor_name, instructor_office)
SELECT DISTINCT instructor_name, instructor_office
FROM courses;

-- 3. courses ცხრილში instructor_id სვეტის დამატება
ALTER TABLE courses
ADD COLUMN instructor_id INTEGER;

-- 4. კურსების დაკავშირება ლექტორებთან
UPDATE courses c
SET instructor_id = i.id
FROM instructors i
WHERE c.instructor_name = i.instructor_name;

-- 5. ძველი ლექტორის სვეტების წაშლა
ALTER TABLE courses
DROP COLUMN instructor_name;

-- ძველი ლექტორის ოთახის სვეტის წაშლა
ALTER TABLE courses
DROP COLUMN instructor_office;

-- 6. Foreign Key კავშირის დამატება
ALTER TABLE courses
ADD CONSTRAINT fk_courses_instructors
FOREIGN KEY (instructor_id) REFERENCES instructors(id);

-- საბოლოო შედეგების შემოწმება
-- საბოლოო შემოწმება: 1NF ცხრილი
SELECT * FROM registration_1nf;

-- სტუდენტების ცხრილის შემოწმება
SELECT * FROM students;

-- კურსების ცხრილის შემოწმება
SELECT * FROM courses;

-- ჩარიცხვების ცხრილის შემოწმება
SELECT * FROM enrollments;

-- ლექტორების ცხრილის შემოწმება
SELECT * FROM instructors;
