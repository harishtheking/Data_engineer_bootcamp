-- Create Table
CREATE TABLE employees (
    id INT,
    name VARCHAR(50),
    age INT,
    city VARCHAR(50),
    skills VARCHAR(200)
);

-- Insert sample data
INSERT INTO employees VALUES
(1, 'Harish', 28, 'Hyderabad', 'Python,SQL,AWS'),
(2, 'Ravi', 25, 'Bangalore', 'Java,Kafka,Spark'),
(3, 'Sneha', 27, 'Chennai', 'Python,Pandas,Airflow');

-- Query 1: All employees from Hyderabad
SELECT * FROM employees WHERE city = 'Hyderabad';

-- Query 2: Employees skilled in Python
SELECT * FROM employees WHERE skills LIKE '%Python%';

-- Query 3: Count employees by city
SELECT city, COUNT(*) FROM employees GROUP BY city;

