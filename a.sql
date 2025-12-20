-- Create & Drop Database
CREATE DATABASE LPU12;
DROP DATABASE LPU12;
CREATE DATABASE LPU12;
USE LPU12;

-- Table 1
CREATE TABLE MBA_Q2559 (
    UID INT PRIMARY KEY,
    NAME VARCHAR(50),
    AGE INT NOT NULL,
    GENDER CHAR(1),
    CGPA DECIMAL(3,2) NOT NULL
);

INSERT INTO MBA_Q2559 VALUES
(1234, 'ANIL', 20, 'M', 8.00),
(1235, 'AMAN', 20, 'M', 7.00),
(1236, 'ANITA', 20, 'F', 8.00),
(1237, 'AMITA', 20, 'F', 7.00),
(1238, 'AXITA', 20, 'F', 8.00);

SELECT * FROM MBA_Q2559;

-- Fixing use syntax
USE LPU123;
SHOW TABLES;

CREATE DATABASE IF NOT EXISTS LPU12;
CREATE DATABASE IF NOT EXISTS LPU2;
DROP DATABASE IF EXISTS LPU3;

USE LPU12;

INSERT INTO MBA_Q2559 VALUES
(2365, 'SUMIT', 21, 'M', 8.00),
(2368, 'SUMITRA', 21, 'F', 9.00);

SELECT * FROM MBA_Q2559;

-- Table 2
USE LPU12;

CREATE TABLE table_1211 (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    age INT NOT NULL,
    salary INT DEFAULT 30000
);

INSERT INTO table_1211 VALUES
(121, 'AMIT', 21, 20000),
(122, 'AMRIT', 22, 2000),
(123, 'AMITA', 25, 40000);

SELECT * FROM table_1211;

INSERT INTO table_1211 (id, name, age) VALUES
(125, 'SUMIT', 25);

INSERT INTO table_1211 (id, name, age) VALUES
(126, 'SUMI', 25),
(127, 'SONAL', 26),
(128, 'TARUN', 24),
(129, 'MINAL', 25),
(130, 'SAMARTH', 25),
(132, 'SUUMI', 25); -- Removed empty name

SELECT * FROM table_1211;

-- Table 3 (Foreign Key Example)
CREATE TABLE Employee (
    EmpID INT PRIMARY KEY,
    EmpName VARCHAR(100) NOT NULL
);

CREATE TABLE Dependent (
    EmpID INT,
    DependentName VARCHAR(100),
    Relationship VARCHAR(50),
    PRIMARY KEY (EmpID, DependentName),
    FOREIGN KEY (EmpID) REFERENCES Employee(EmpID)
);

SELECT * FROM Employee;
SELECT * FROM Dependent;

INSERT INTO Employee VALUES
(126, 'SUMI'),
(127, 'SONAL');

-- Normalization Example
USE LPU123;

CREATE TABLE StudentCourses_1NF (
    student_id INT,
    student_name VARCHAR(50),
    course VARCHAR(50),
    instructor VARCHAR(50)
);

CREATE TABLE Students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(50)
);

CREATE TABLE Courses (
    course VARCHAR(50) PRIMARY KEY,
    instructor VARCHAR(50)
);

CREATE TABLE Enrollments (
    student_id INT,
    course VARCHAR(50),
    PRIMARY KEY (student_id, course),
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course) REFERENCES Courses(course)
);

CREATE TABLE Instructors (
    instructor_id INT PRIMARY KEY,
    instructor_name VARCHAR(50),
    dept VARCHAR(50),
    email VARCHAR(100)
);

CREATE TABLE Courses_3NF (
    course VARCHAR(50) PRIMARY KEY,
    instructor_id INT,
    FOREIGN KEY (instructor_id) REFERENCES Instructors(instructor_id)
);

-- Customer Table (CASE Statement)
USE LPU12;

CREATE TABLE customers (
    Customer_ID INT,
    Name VARCHAR(255),
    Age INT,
    City VARCHAR(255),
    Total_Purchases_USD DECIMAL(10, 2)
);

INSERT INTO customers VALUES
(101, 'Alice', 25, 'New York', 550.00),
(102, 'Bob', 30, 'Los Angeles', 1200.00),
(103, 'Charlie', 35, 'Chicago', 450.00),
(104, 'David', 40, 'New York', 800.00),
(105, 'Eve', 22, 'Chicago', 250.00),
(106, 'Frank', 28, 'Los Angeles', 1500.00),
(107, 'Grace', 45, 'New York', 600.00),
(108, 'Heidi', 33, 'Chicago', 950.00);

SELECT
    Customer_ID,
    Name,
    Age,
    City,
    Total_Purchases_USD,
    CASE
        WHEN Total_Purchases_USD > 1000 THEN 'High Value'
        ELSE 'Standard'
    END AS Customer_Tier
FROM customers
WHERE
    (CASE
        WHEN Total_Purchases_USD > 1000 THEN 'High Value'
        ELSE 'Standard'
    END) = 'High Value'
    AND City = 'Los Angeles';

-- Employee Table (Renamed)
CREATE TABLE employee_details (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    department VARCHAR(50),
    salary DECIMAL(10,2)
);

INSERT INTO employee_details VALUES
(1, 'Rahul', 'Sharma', 'Finance', 55000.00),
(2, 'Priya', 'Kapoor', 'HR', 48000.00),
(3, 'Amit', 'Verma', 'IT', 75000.00),
(4, 'Neha', 'Singh', 'Marketing', 51000.00),
(5, 'Rohan', 'Gupta', 'Finance', 60000.00),
(6, 'Simran', 'Kaur', 'IT', 82000.00),
(7, 'Arjun', 'Mehta', 'Sales', 45000.00),
(8, 'Sneha', 'Agarwal', 'HR', 52000.00),
(9, 'Vikram', 'Patel', 'IT', 90000.00),
(10, 'Karan', 'Bose', 'Sales', 47000.00);

-- Aggregation Queries
SELECT * FROM employee_details;
SELECT COUNT(*) AS total_records FROM employee_details;
SELECT SUM(salary) AS total_salary_cost FROM employee_details;
SELECT AVG(salary) AS average_salary FROM employee_details;
SELECT MIN(salary) AS lowest_salary FROM employee_details;
SELECT MAX(salary) AS highest_salary FROM employee_details;

-- GROUP BY
SELECT department, SUM(salary) AS total_salary
FROM employee_details
GROUP BY department;

SELECT department, AVG(salary) AS average_salary
FROM employee_details
GROUP BY department;

SELECT department, COUNT(*) AS total_employees
FROM employee_details
GROUP BY department
HAVING COUNT(*) > 2;

SELECT department, MIN(salary) AS min_salary, MAX(salary) AS max_salary,
AVG(salary) AS avg_salary
FROM employee_details
GROUP BY department
HAVING MAX(salary) > 80000;

-- Subqueries
SELECT first_name, last_name, salary
FROM employee_details
WHERE salary > (SELECT AVG(salary) FROM employee_details);

SELECT first_name, last_name, salary,
       (SELECT AVG(salary) FROM employee_details) AS overall_avg_salary
FROM employee_details;

SELECT department, avg_salary
FROM (
    SELECT department, AVG(salary) AS avg_salary
    FROM employee_details
    GROUP BY department
) AS dept_data
ORDER BY avg_salary DESC;

SELECT first_name, last_name, department, salary
FROM employee_details
WHERE department IN (
    SELECT department
    FROM employee_details
    WHERE salary = (SELECT MAX(salary) FROM employee_details)
);

SELECT first_name, last_name, salary
FROM employee_details
WHERE EXISTS (
    SELECT 1 FROM employee_details
    GROUP BY department
    HAVING COUNT(*) > 5
);

-- JOIN with departments
CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    department VARCHAR(50),
    location VARCHAR(50)
);

INSERT INTO departments VALUES
(1, 'Finance', 'Mumbai'),
(2, 'HR', 'Delhi'),
(3, 'IT', 'Bangalore'),
(4, 'Sales', 'Pune'),
(5, 'Marketing', 'Hyderabad');

SELECT e.first_name, e.last_name, e.department, d.location
FROM employee_details e
INNER JOIN departments d ON e.department = d.department;

SELECT e.first_name, e.last_name, e.department, d.location
FROM employee_details e
LEFT JOIN departments d ON e.department = d.department;

SELECT e.first_name, e.last_name, e.department, d.location
FROM employee_details e
RIGHT JOIN departments d ON e.department = d.department;

-- FULL OUTER JOIN (MySQL alternative using UNION)
SELECT e.first_name, e.last_name, e.department, d.location
FROM employee_details e
LEFT JOIN departments d ON e.department = d.department

UNION

SELECT e.first_name, e.last_name, e.department, d.location
FROM employee_details e
RIGHT JOIN departments d ON e.department = d.department;

-- CROSS JOIN
SELECT e.first_name, e.last_name, d.department, d.location
FROM employee_details e
CROSS JOIN departments d;






