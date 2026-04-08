# 📘 The SQL Bible — Complete Reference Guide
> From Foundations to Advanced Mastery | 27 Sections | Concepts · Usage · Examples · Patterns · Templates

---

## Table of Contents
1. [Foundations](#1-foundations)
2. [Database Design & Normalization](#2-database-design--normalization)
3. [Basic CRUD](#3-basic-crud)
4. [Constraints In Depth](#4-constraints-in-depth)
5. [Filtering & Sorting](#5-filtering--sorting)
6. [Aggregate Functions & Grouping](#6-aggregate-functions--grouping)
7. [Joins](#7-joins)
8. [Subqueries](#8-subqueries)
9. [Set Operators](#9-set-operators)
10. [NULL Handling & Conditional Logic](#10-null-handling--conditional-logic)
11. [String, Date & Math Functions](#11-string-date--math-functions)
12. [String Patterns & Regex](#12-string-patterns--regex)
13. [JSON & Semi-Structured Data](#13-json--semi-structured-data)
14. [Window Functions](#14-window-functions)
15. [Analytical & Reporting SQL](#15-analytical--reporting-sql)
16. [CTEs (Common Table Expressions)](#16-ctes-common-table-expressions)
17. [Temp Tables & Table Variables](#17-temp-tables--table-variables)
18. [Indexes](#18-indexes)
19. [Views](#19-views)
20. [Partitioning](#20-partitioning)
21. [Transactions & ACID](#21-transactions--acid)
22. [Stored Procedures & Functions](#22-stored-procedures--functions)
23. [Query Optimization](#23-query-optimization)
24. [Security & Permissions](#24-security--permissions)
25. [Data Import / Export](#25-data-import--export)
26. [Patterns & Templates](#26-patterns--templates)
27. [Quick Reference](#27-quick-reference)

---

## 1. Foundations

### What is SQL?
SQL (Structured Query Language) is the standard language for interacting with **Relational Database Management Systems (RDBMS)**. It lets you store, retrieve, update, and delete structured data.

### Key RDBMS Concepts

| Concept | Description |
|---|---|
| **Database** | A container holding one or more tables |
| **Table** | A grid of rows and columns (like a spreadsheet) |
| **Row / Record** | A single data entry in a table |
| **Column / Field** | An attribute of the data |
| **Schema** | The structure/blueprint of the database |
| **Query** | An instruction sent to the database |

### Keys

| Key Type | Description |
|---|---|
| **Primary Key (PK)** | Uniquely identifies each row. Cannot be NULL. |
| **Foreign Key (FK)** | A column that references a PK in another table |
| **Unique Key (UK)** | Ensures all values in a column are distinct |
| **Composite Key** | A PK made of two or more columns |
| **Candidate Key** | Any column that could be a PK |
| **Surrogate Key** | An artificial PK (e.g., auto-increment ID) |
| **Natural Key** | A real-world value used as PK (e.g., email) |

### Data Types

| Category | Types | Use For |
|---|---|---|
| Integer | `INT`, `BIGINT`, `SMALLINT`, `TINYINT` | Whole numbers, IDs, counts |
| Decimal | `DECIMAL(p,s)`, `NUMERIC`, `FLOAT`, `REAL` | Money, measurements |
| String | `VARCHAR(n)`, `CHAR(n)`, `TEXT` | Names, descriptions |
| Date/Time | `DATE`, `TIME`, `DATETIME`, `TIMESTAMP` | Dates, events, logs |
| Boolean | `BOOLEAN`, `BIT` | True/False flags |
| Binary | `BLOB`, `BYTEA`, `VARBINARY` | Files, images |
| JSON | `JSON`, `JSONB` | Semi-structured data |

> **Tip:** Use `VARCHAR` over `CHAR` unless all values are fixed-length (e.g., country codes). Use `DECIMAL` over `FLOAT` for money — floats have precision issues.

### SQL Sublanguages

| Sublanguage | Stands For | Commands | Purpose |
|---|---|---|---|
| **DDL** | Data Definition Language | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | Define structure |
| **DML** | Data Manipulation Language | `INSERT`, `UPDATE`, `DELETE`, `MERGE` | Manipulate data |
| **DQL** | Data Query Language | `SELECT` | Retrieve data |
| **DCL** | Data Control Language | `GRANT`, `REVOKE` | Permissions |
| **TCL** | Transaction Control Language | `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Transactions |

---

## 2. Database Design & Normalization

### ER Diagrams & Schema Design Thinking

An **Entity-Relationship (ER) diagram** maps out your tables (entities) and how they relate before writing any SQL.

**Relationships:**
- **One-to-One (1:1):** One user has one profile
- **One-to-Many (1:N):** One customer has many orders
- **Many-to-Many (M:N):** Students enroll in many courses; courses have many students → needs a junction table

### Normalization

Normalization removes redundancy and ensures data integrity. Each "Normal Form" is a rule set.

---

**First Normal Form (1NF)**
- Each column holds atomic (indivisible) values
- No repeating groups or arrays in columns
- Each row is unique

**Problem (violates 1NF):**
```
| order_id | products              |
|----------|-----------------------|
| 1        | Apple, Banana, Orange |
```

**Fixed (1NF):**
```
| order_id | product  |
|----------|----------|
| 1        | Apple    |
| 1        | Banana   |
| 1        | Orange   |
```

---

**Second Normal Form (2NF)**
- Must be in 1NF
- Every non-key column must depend on the **entire** primary key (no partial dependency)
- Applies when PK is composite

**Problem (violates 2NF):**
```
| order_id | product_id | product_name | qty |
-- product_name depends only on product_id, not the full PK (order_id + product_id)
```

**Fixed (2NF):** Split into two tables:
```sql
-- Orders table
CREATE TABLE order_items (order_id INT, product_id INT, qty INT, PRIMARY KEY(order_id, product_id));

-- Products table
CREATE TABLE products (product_id INT PRIMARY KEY, product_name VARCHAR(100));
```

---

**Third Normal Form (3NF)**
- Must be in 2NF
- No transitive dependencies (non-key column depending on another non-key column)

**Problem (violates 3NF):**
```
| emp_id | dept_id | dept_name |
-- dept_name depends on dept_id, not on emp_id
```

**Fixed (3NF):**
```sql
CREATE TABLE employees (emp_id INT PRIMARY KEY, dept_id INT);
CREATE TABLE departments (dept_id INT PRIMARY KEY, dept_name VARCHAR(100));
```

---

**Boyce-Codd Normal Form (BCNF)**
- A stricter version of 3NF
- Every determinant must be a candidate key
- Handles edge cases 3NF misses with overlapping composite keys

---

### Normalize vs Denormalize

| | Normalized | Denormalized |
|---|---|---|
| **Redundancy** | Low | High |
| **Storage** | Less | More |
| **Write speed** | Faster | Slower (update anomalies) |
| **Read speed** | Slower (needs JOINs) | Faster (pre-joined) |
| **Best for** | OLTP (transactional systems) | OLAP (analytics/reporting) |

> **Rule of Thumb:** Normalize for writes (e-commerce, banking), denormalize for reads (dashboards, data warehouses).

### Surrogate vs Natural Keys

| | Surrogate Key | Natural Key |
|---|---|---|
| **What** | Auto-generated ID (`id SERIAL`) | Real-world value (`email`, `SSN`) |
| **Pros** | Stable, simple, no business logic | Human-readable, self-documenting |
| **Cons** | Meaningless without context | Can change, privacy risks |
| **Recommended** | Yes (default choice) | Only if truly immutable |

### Junction / Bridge Tables (Many-to-Many)

**Problem:** Students can enroll in many courses; courses have many students.

```sql
CREATE TABLE students  (student_id INT PRIMARY KEY, name VARCHAR(100));
CREATE TABLE courses   (course_id  INT PRIMARY KEY, title VARCHAR(100));

-- Junction table resolves M:N
CREATE TABLE enrollments (
    student_id INT REFERENCES students(student_id),
    course_id  INT REFERENCES courses(course_id),
    enrolled_at DATE,
    PRIMARY KEY (student_id, course_id)
);
```

> **Example Problem:** Find all courses a student named "Rahul" is enrolled in.
```sql
SELECT c.title
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE s.name = 'Rahul';
```

---

## 3. Basic CRUD

### CREATE TABLE
```sql
CREATE TABLE employees (
    emp_id     SERIAL PRIMARY KEY,
    name       VARCHAR(100) NOT NULL,
    email      VARCHAR(150) UNIQUE,
    salary     DECIMAL(10, 2) DEFAULT 0.00,
    hire_date  DATE,
    dept_id    INT
);
```

### ALTER TABLE
```sql
ALTER TABLE employees ADD COLUMN phone VARCHAR(20);        -- Add column
ALTER TABLE employees DROP COLUMN phone;                   -- Remove column
ALTER TABLE employees ALTER COLUMN salary SET DEFAULT 5000;-- Change default
ALTER TABLE employees RENAME COLUMN name TO full_name;     -- Rename column
ALTER TABLE employees RENAME TO staff;                     -- Rename table
```

### DROP TABLE
```sql
DROP TABLE employees;             -- Delete table permanently
DROP TABLE IF EXISTS employees;   -- Safe version (no error if not exists)
TRUNCATE TABLE employees;         -- Delete all rows but keep structure
```

### SELECT
```sql
SELECT * FROM employees;                          -- All columns
SELECT name, salary FROM employees;               -- Specific columns
SELECT name, salary * 1.1 AS new_salary           -- Computed column
FROM employees;
```

### INSERT
```sql
-- Single row
INSERT INTO employees (name, email, salary, hire_date, dept_id)
VALUES ('Rahul Sharma', 'rahul@example.com', 75000, '2023-01-15', 3);

-- Multiple rows
INSERT INTO employees (name, salary, dept_id) VALUES
    ('Priya Singh',  80000, 2),
    ('Amit Kumar',   65000, 1),
    ('Neha Gupta',   90000, 3);

-- Insert from another table
INSERT INTO archive_employees
SELECT * FROM employees WHERE hire_date < '2020-01-01';
```

### UPDATE
```sql
-- Update one column
UPDATE employees SET salary = 85000 WHERE emp_id = 1;

-- Update multiple columns
UPDATE employees
SET salary = salary * 1.10, dept_id = 2
WHERE dept_id = 1 AND salary < 70000;
```

> ⚠️ **Always use WHERE with UPDATE.** Without it, every row is updated.

### DELETE
```sql
DELETE FROM employees WHERE emp_id = 5;
DELETE FROM employees WHERE hire_date < '2015-01-01';
```

> ⚠️ **Always use WHERE with DELETE.** Without it, all rows are deleted.

**Example Problem:** Give a 15% raise to all employees in department 3 hired before 2022.
```sql
UPDATE employees
SET salary = salary * 1.15
WHERE dept_id = 3 AND hire_date < '2022-01-01';
```

---

## 4. Constraints In Depth

### All Constraint Types

```sql
CREATE TABLE orders (
    order_id   SERIAL PRIMARY KEY,                     -- PRIMARY KEY
    customer_id INT NOT NULL,                          -- NOT NULL
    status     VARCHAR(20) DEFAULT 'pending',          -- DEFAULT
    amount     DECIMAL(10,2) CHECK (amount > 0),       -- CHECK
    ref_code   VARCHAR(50) UNIQUE,                     -- UNIQUE
    created_at TIMESTAMP DEFAULT NOW(),
    FOREIGN KEY (customer_id) REFERENCES customers(id) -- FOREIGN KEY
);
```

### ON DELETE / ON UPDATE Behavior

```sql
CREATE TABLE orders (
    order_id    SERIAL PRIMARY KEY,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
        ON DELETE CASCADE      -- If customer deleted, delete their orders too
        ON UPDATE CASCADE      -- If customer id changes, update orders too
);
```

| Action | Behavior |
|---|---|
| `CASCADE` | Automatically propagate the change to child rows |
| `SET NULL` | Set FK column to NULL when parent is deleted |
| `SET DEFAULT` | Set FK column to its default when parent is deleted |
| `RESTRICT` | Prevent deletion if child rows exist |
| `NO ACTION` | Like RESTRICT but checked at end of transaction |

### When to Use What

| Scenario | Use |
|---|---|
| Delete user and all their posts | `ON DELETE CASCADE` |
| Anonymize user but keep orders | `ON DELETE SET NULL` |
| Never allow deleting a referenced parent | `ON DELETE RESTRICT` |
| Invoice line items tied to product | `ON DELETE RESTRICT` (protect data integrity) |

### Deferrable Constraints (PostgreSQL)

By default, FK constraints are checked immediately. `DEFERRABLE` lets you delay the check to end of transaction — useful when inserting rows that reference each other.

```sql
ALTER TABLE orders
ADD CONSTRAINT fk_customer
FOREIGN KEY (customer_id) REFERENCES customers(id)
DEFERRABLE INITIALLY DEFERRED;
```

### FK Constraints & Performance

- FKs add an implicit index on the referencing column in some databases (SQL Server yes, PostgreSQL no — must add manually)
- Always index FK columns to avoid slow JOINs and DELETE cascades

```sql
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
```

> **Example Problem:** You have `customers` and `orders` tables. When a customer account is closed, their orders should be anonymized (customer_id set to NULL), not deleted.
```sql
ALTER TABLE orders
ADD CONSTRAINT fk_cust FOREIGN KEY (customer_id)
REFERENCES customers(id) ON DELETE SET NULL;
```

---

## 5. Filtering & Sorting

### WHERE Clause
```sql
SELECT * FROM employees WHERE salary > 70000;
SELECT * FROM employees WHERE dept_id = 3 AND salary > 60000;
SELECT * FROM employees WHERE dept_id = 1 OR dept_id = 2;
SELECT * FROM employees WHERE NOT dept_id = 3;
```

### IN / NOT IN
```sql
SELECT * FROM employees WHERE dept_id IN (1, 2, 3);
SELECT * FROM employees WHERE status NOT IN ('inactive', 'terminated');
```

> ⚠️ `NOT IN` returns no rows if the list contains a NULL. Use `NOT EXISTS` instead when possible.

### BETWEEN
```sql
SELECT * FROM employees WHERE salary BETWEEN 50000 AND 80000;
SELECT * FROM orders WHERE order_date BETWEEN '2024-01-01' AND '2024-12-31';
-- BETWEEN is inclusive on both ends
```

### LIKE / ILIKE
```sql
SELECT * FROM employees WHERE name LIKE 'R%';      -- Starts with R
SELECT * FROM employees WHERE name LIKE '%kumar';   -- Ends with kumar
SELECT * FROM employees WHERE name LIKE '%ar%';     -- Contains 'ar'
SELECT * FROM employees WHERE name LIKE '_ita';     -- 4 chars, ends in 'ita'
SELECT * FROM employees WHERE name ILIKE 'rahul%';  -- Case-insensitive (PostgreSQL)
```

| Wildcard | Matches |
|---|---|
| `%` | Zero or more characters |
| `_` | Exactly one character |

### IS NULL / IS NOT NULL
```sql
SELECT * FROM employees WHERE manager_id IS NULL;      -- Top-level managers
SELECT * FROM employees WHERE email IS NOT NULL;
```

> ⚠️ Never use `= NULL`. It always returns false. Always use `IS NULL`.

### ORDER BY
```sql
SELECT * FROM employees ORDER BY salary DESC;             -- Highest first
SELECT * FROM employees ORDER BY dept_id ASC, salary DESC;-- Multi-column sort
SELECT * FROM employees ORDER BY salary DESC NULLS LAST;  -- NULLs at end
```

### LIMIT / OFFSET
```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 10;        -- Top 10
SELECT * FROM employees ORDER BY salary DESC LIMIT 10 OFFSET 20; -- Page 3
```

**Example Problem:** Find the 5 most recently hired employees in department 2.
```sql
SELECT name, hire_date
FROM employees
WHERE dept_id = 2
ORDER BY hire_date DESC
LIMIT 5;
```

---

## 6. Aggregate Functions & Grouping

### Aggregate Functions

```sql
SELECT
    COUNT(*)           AS total_rows,       -- Count all rows (incl NULLs)
    COUNT(email)       AS rows_with_email,  -- Count non-NULL values
    COUNT(DISTINCT dept_id) AS num_depts,   -- Count unique values
    SUM(salary)        AS total_salary,
    AVG(salary)        AS avg_salary,
    MIN(salary)        AS lowest_salary,
    MAX(salary)        AS highest_salary
FROM employees;
```

> 💡 `COUNT(*)` counts all rows. `COUNT(column)` skips NULLs. `COUNT(DISTINCT col)` counts unique non-null values.

### GROUP BY

```sql
-- Salary stats per department
SELECT
    dept_id,
    COUNT(*)       AS headcount,
    AVG(salary)    AS avg_salary,
    MAX(salary)    AS top_salary
FROM employees
GROUP BY dept_id
ORDER BY avg_salary DESC;
```

### HAVING — Filter on Aggregates

```sql
-- Departments with more than 5 employees AND average salary > 70k
SELECT dept_id, COUNT(*) AS headcount, AVG(salary) AS avg_salary
FROM employees
GROUP BY dept_id
HAVING COUNT(*) > 5 AND AVG(salary) > 70000;
```

### WHERE vs HAVING

| | WHERE | HAVING |
|---|---|---|
| **Filters** | Individual rows | Grouped results |
| **Runs** | Before GROUP BY | After GROUP BY |
| **Can use aggregates?** | No | Yes |
| **Use when** | Filtering raw data | Filtering aggregated data |

```sql
-- WHERE: filter rows BEFORE grouping
SELECT dept_id, AVG(salary)
FROM employees
WHERE hire_date > '2020-01-01'   -- Only recent hires
GROUP BY dept_id
HAVING AVG(salary) > 60000;      -- Only depts with high avg salary
```

**Example Problem:** Find all departments where the total salary bill exceeds ₹5,00,000 and has more than 3 employees.
```sql
SELECT dept_id, COUNT(*) AS emp_count, SUM(salary) AS total_salary
FROM employees
GROUP BY dept_id
HAVING SUM(salary) > 500000 AND COUNT(*) > 3;
```

---

## 7. Joins

### Visual Guide

```
INNER JOIN          LEFT JOIN           RIGHT JOIN         FULL OUTER JOIN
  A ∩ B               All A               All B               A ∪ B
  [  (■■)  ]         [■■■(■■)  ]         [  (■■)■■■]        [■■■(■■)■■■]
```

### INNER JOIN — Only matching rows from both tables
```sql
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;
-- Employees with NO dept_id and depts with NO employees are excluded
```

### LEFT JOIN — All rows from left table, matched from right
```sql
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;
-- All employees included; dept_name is NULL if no match
```

### RIGHT JOIN — All rows from right table, matched from left
```sql
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;
-- All departments included; name is NULL if no match
```

### FULL OUTER JOIN — All rows from both tables
```sql
SELECT e.name, d.dept_name
FROM employees e
FULL OUTER JOIN departments d ON e.dept_id = d.dept_id;
-- NULL on either side where there's no match
```

### CROSS JOIN — Every combination of rows
```sql
SELECT p.product_name, c.color
FROM products p
CROSS JOIN colors c;
-- If products has 10 rows and colors has 5, result has 50 rows
-- Use for: generating combinations, calendars, test data
```

### SELF JOIN — Table joined to itself
```sql
-- Find each employee and their manager
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.emp_id;
```

### Multi-table Join
```sql
SELECT o.order_id, c.name, p.product_name, oi.qty
FROM orders o
JOIN customers c  ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p   ON oi.product_id = p.product_id;
```

### Join on Multiple Conditions
```sql
SELECT * FROM sales s
JOIN targets t ON s.region = t.region AND s.year = t.year;
```

### LATERAL Join (PostgreSQL) — Correlated subquery in FROM
```sql
-- Get top 3 orders per customer (LATERAL lets subquery reference outer table)
SELECT c.name, o.order_id, o.amount
FROM customers c
JOIN LATERAL (
    SELECT order_id, amount FROM orders
    WHERE customer_id = c.customer_id
    ORDER BY amount DESC LIMIT 3
) o ON true;
```

### Anti-Join Pattern — Rows in A with NO match in B
```sql
-- Customers who have never placed an order
SELECT c.*
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;   -- The "anti-join" condition
```

### When to Use Which Join

| Scenario | Join |
|---|---|
| Only want records with matches on both sides | `INNER JOIN` |
| Keep all left rows, optional right data | `LEFT JOIN` |
| Find records in A with no match in B | `LEFT JOIN ... WHERE B.id IS NULL` |
| Combine all records from both tables | `FULL OUTER JOIN` |
| Generate all combinations | `CROSS JOIN` |
| Hierarchy / tree data | `SELF JOIN` |
| Row-by-row correlated subquery | `LATERAL JOIN` |

**Example Problem:** List all customers who placed orders in 2024 along with the count of their orders, including customers with zero orders.
```sql
SELECT c.name, COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
    AND YEAR(o.order_date) = 2024
GROUP BY c.customer_id, c.name
ORDER BY order_count DESC;
```

---

## 8. Subqueries

### Scalar Subquery — Returns single value
```sql
-- Employees earning more than company average
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

### Inline View — Subquery in FROM
```sql
SELECT dept_id, avg_sal
FROM (
    SELECT dept_id, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY dept_id
) AS dept_averages
WHERE avg_sal > 70000;
```

### Correlated Subquery — References outer query
```sql
-- Employees earning more than their department's average
SELECT name, salary, dept_id
FROM employees e
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
    WHERE dept_id = e.dept_id  -- references outer query
);
```

> ⚠️ Correlated subqueries run once per row — can be slow on large tables. Consider rewriting with a JOIN or window function.

### EXISTS / NOT EXISTS
```sql
-- Customers who have at least one order
SELECT * FROM customers c
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id
);

-- Products never ordered
SELECT * FROM products p
WHERE NOT EXISTS (
    SELECT 1 FROM order_items oi WHERE oi.product_id = p.product_id
);
```

> 💡 `EXISTS` stops searching as soon as one match is found. It's often faster than `IN` for large datasets.

### Subquery vs JOIN — Decision Guide

| Scenario | Use |
|---|---|
| Simple filtering against a list | `IN (subquery)` |
| Check existence without needing data | `EXISTS` |
| Need columns from both tables | `JOIN` |
| Aggregate in filter condition | Scalar subquery |
| Complex intermediate result | Inline view / CTE |

**Example Problem:** Find the names of employees who work in the department with the highest average salary.
```sql
SELECT name FROM employees
WHERE dept_id = (
    SELECT dept_id FROM employees
    GROUP BY dept_id
    ORDER BY AVG(salary) DESC
    LIMIT 1
);
```

---

## 9. Set Operators

Set operators combine results of two or more SELECT statements.

**Rules:**
- Both queries must have the same number of columns
- Corresponding columns must have compatible data types
- Column names come from the first query

### UNION — Combine and remove duplicates
```sql
SELECT name FROM employees_india
UNION
SELECT name FROM employees_usa;
-- Removes duplicate names
```

### UNION ALL — Combine and keep duplicates (faster)
```sql
SELECT product_id FROM orders_2023
UNION ALL
SELECT product_id FROM orders_2024;
-- Keeps all rows including duplicates
```

### INTERSECT — Only rows in BOTH results
```sql
SELECT customer_id FROM orders_2023
INTERSECT
SELECT customer_id FROM orders_2024;
-- Customers who ordered in both years
```

### EXCEPT / MINUS — Rows in first but NOT in second
```sql
SELECT customer_id FROM customers
EXCEPT
SELECT customer_id FROM orders;
-- Customers who have NEVER ordered
```

> Note: `MINUS` is the Oracle equivalent of `EXCEPT`.

### Gotchas

- `UNION` is slower than `UNION ALL` because it does a dedup step
- `INTERSECT` and `EXCEPT` not available in all MySQL versions (use JOINs instead)
- NULL = NULL in set operations (two NULLs are treated as equal, unlike in WHERE)

**Example Problem:** Find product IDs that appeared in 2023 orders but NOT in 2024 orders (discontinued products).
```sql
SELECT product_id FROM order_items WHERE YEAR(order_date) = 2023
EXCEPT
SELECT product_id FROM order_items WHERE YEAR(order_date) = 2024;
```

---

## 10. NULL Handling & Conditional Logic

### Understanding NULL
NULL means "unknown" or "missing" — it is not zero, not empty string, not false.

```sql
NULL = NULL   → NULL (not TRUE!)
NULL + 5      → NULL
NULL || 'Hi'  → NULL (in most databases)
```

### COALESCE — First non-NULL value
```sql
-- Return display name, fallback to email, fallback to 'Anonymous'
SELECT COALESCE(display_name, email, 'Anonymous') AS user_name
FROM users;

-- Replace NULL salary with 0
SELECT name, COALESCE(salary, 0) AS salary FROM employees;
```

### NULLIF — Return NULL if two values are equal
```sql
-- Avoid division by zero
SELECT total_sales / NULLIF(num_transactions, 0) AS avg_transaction
FROM daily_stats;

-- If score is -1 (sentinel value), treat as NULL
SELECT NULLIF(score, -1) AS score FROM results;
```

### IFNULL (MySQL) / NVL (Oracle)
```sql
SELECT IFNULL(commission, 0) FROM sales;   -- MySQL
SELECT NVL(commission, 0) FROM sales;      -- Oracle
-- Both equivalent to COALESCE(commission, 0)
```

### CASE WHEN — Conditional Logic
```sql
-- Simple CASE
SELECT name,
    CASE dept_id
        WHEN 1 THEN 'Engineering'
        WHEN 2 THEN 'Marketing'
        WHEN 3 THEN 'Sales'
        ELSE 'Other'
    END AS dept_name
FROM employees;

-- Searched CASE (more flexible)
SELECT name, salary,
    CASE
        WHEN salary < 50000  THEN 'Junior'
        WHEN salary < 80000  THEN 'Mid-level'
        WHEN salary < 120000 THEN 'Senior'
        ELSE 'Executive'
    END AS grade
FROM employees;
```

### IIF (SQL Server shorthand)
```sql
SELECT name, IIF(salary > 70000, 'High', 'Low') AS salary_band FROM employees;
-- Equivalent to: CASE WHEN salary > 70000 THEN 'High' ELSE 'Low' END
```

### GREATEST / LEAST
```sql
SELECT GREATEST(score1, score2, score3) AS best_score FROM tests;
SELECT LEAST(price_a, price_b, price_c) AS cheapest FROM pricing;
-- Note: if ANY argument is NULL, result is NULL in most databases
```

### CAST / CONVERT
```sql
SELECT CAST('2024-01-15' AS DATE);
SELECT CAST(salary AS VARCHAR(20)) FROM employees;
SELECT CAST(3.99 AS INT);              -- Truncates to 3

-- SQL Server syntax
SELECT CONVERT(DATE, '2024-01-15');
SELECT CONVERT(VARCHAR, salary, 1);    -- with style code
```

### FORMAT / TO_CHAR
```sql
-- PostgreSQL
SELECT TO_CHAR(salary, 'FM999,999.00') FROM employees;     -- ₹75,000.00
SELECT TO_CHAR(hire_date, 'DD Mon YYYY') FROM employees;   -- 15 Jan 2023

-- MySQL
SELECT FORMAT(salary, 2) FROM employees;                   -- 75,000.00

-- SQL Server
SELECT FORMAT(salary, 'C', 'en-IN') FROM employees;       -- ₹75,000.00
```

### NULL Gotchas Summary

| Situation | Gotcha | Fix |
|---|---|---|
| `WHERE col = NULL` | Always returns 0 rows | Use `IS NULL` |
| `WHERE col != NULL` | Always returns 0 rows | Use `IS NOT NULL` |
| `COUNT(col)` | Skips NULLs | Use `COUNT(*)` if you want all rows |
| `SUM(col)` | NULLs ignored (ok) | Use `COALESCE(SUM(col), 0)` if you want 0 |
| `NOT IN (list with NULL)` | Returns no rows | Use `NOT EXISTS` instead |
| JOIN on NULL column | Rows never match | NULLs don't join — handle separately |
| `ORDER BY col` | NULLs go first (PostgreSQL) | Use `NULLS LAST` |

**Example Problem:** Calculate the average bonus per employee, treating NULL bonuses as 0.
```sql
SELECT name, AVG(COALESCE(bonus, 0)) AS avg_bonus FROM employees GROUP BY name;
```

---

## 11. String, Date & Math Functions

### String Functions

```sql
SELECT CONCAT(first_name, ' ', last_name) AS full_name FROM employees;
SELECT CONCAT_WS(', ', city, state, country) AS address FROM locations;

SELECT LENGTH('Hello World');           -- 11
SELECT CHAR_LENGTH(name) FROM users;    -- multibyte safe (MySQL)

SELECT UPPER('hello');                  -- HELLO
SELECT LOWER('HELLO');                  -- hello
SELECT INITCAP('hello world');          -- Hello World (PostgreSQL)

SELECT TRIM('  hello  ');               -- 'hello'
SELECT LTRIM('  hello  ');             -- 'hello  '
SELECT RTRIM('  hello  ');             -- '  hello'
SELECT TRIM(BOTH 'x' FROM 'xxhelloxx');-- 'hello'

SELECT SUBSTRING('Hello World', 1, 5); -- 'Hello'
SELECT LEFT('Hello World', 5);         -- 'Hello'
SELECT RIGHT('Hello World', 5);        -- 'World'

SELECT REPLACE('Hello World', 'World', 'SQL'); -- 'Hello SQL'

SELECT POSITION('World' IN 'Hello World');  -- 7
SELECT INSTR('Hello World', 'World');       -- 7 (MySQL)
SELECT STRPOS('Hello World', 'World');      -- 7 (PostgreSQL)

SELECT LPAD('42', 5, '0');    -- '00042' (pad with zeros)
SELECT RPAD('Hello', 8, '!'); -- 'Hello!!!'

SELECT REVERSE('Hello');      -- 'olleH'
SELECT REPEAT('ab', 3);       -- 'ababab'
```

### Date Functions

```sql
SELECT NOW();                         -- Current date + time
SELECT CURRENT_DATE;                  -- Current date only
SELECT CURRENT_TIME;                  -- Current time only

-- Extract parts
SELECT EXTRACT(YEAR FROM hire_date) FROM employees;
SELECT EXTRACT(MONTH FROM hire_date) FROM employees;
SELECT YEAR(hire_date)  FROM employees;  -- MySQL
SELECT MONTH(hire_date) FROM employees;  -- MySQL
SELECT DAY(hire_date)   FROM employees;  -- MySQL

-- Date arithmetic
-- PostgreSQL
SELECT hire_date + INTERVAL '30 days' FROM employees;
SELECT AGE(NOW(), hire_date) AS tenure FROM employees;

-- MySQL
SELECT DATE_ADD(hire_date, INTERVAL 30 DAY) FROM employees;
SELECT DATEDIFF(NOW(), hire_date) AS days_employed FROM employees;

-- SQL Server
SELECT DATEADD(DAY, 30, hire_date) FROM employees;
SELECT DATEDIFF(DAY, hire_date, GETDATE()) FROM employees;

-- Truncate to period (great for grouping)
SELECT DATE_TRUNC('month', order_date) AS month, COUNT(*) FROM orders GROUP BY 1;

-- Format dates
SELECT TO_CHAR(hire_date, 'YYYY-MM-DD') FROM employees;  -- PostgreSQL
SELECT DATE_FORMAT(hire_date, '%Y-%m-%d') FROM employees; -- MySQL
```

### Math Functions

```sql
SELECT ROUND(3.14159, 2);   -- 3.14
SELECT FLOOR(3.9);           -- 3 (round down)
SELECT CEIL(3.1);            -- 4 (round up)
SELECT TRUNCATE(3.99, 1);    -- 3.9 (truncate, MySQL)
SELECT TRUNC(3.99, 1);       -- 3.9 (truncate, PostgreSQL)

SELECT ABS(-42);             -- 42
SELECT MOD(10, 3);           -- 1 (remainder)
SELECT POWER(2, 10);         -- 1024
SELECT SQRT(144);            -- 12
SELECT LOG(100);             -- 2 (base 10)
SELECT LN(2.718);            -- ~1 (natural log)
SELECT PI();                 -- 3.14159...

SELECT GREATEST(10, 20, 5); -- 20
SELECT LEAST(10, 20, 5);    -- 5
SELECT SIGN(-42);            -- -1 (negative)
SELECT SIGN(42);             -- 1  (positive)
SELECT SIGN(0);              -- 0
```

**Example Problem:** Find all employees whose names start with a vowel and have been employed for more than 3 years.
```sql
SELECT name, hire_date,
       DATEDIFF(CURDATE(), hire_date) / 365 AS years_employed
FROM employees
WHERE UPPER(LEFT(name, 1)) IN ('A','E','I','O','U')
  AND hire_date < DATE_SUB(CURDATE(), INTERVAL 3 YEAR);
```

---

## 12. String Patterns & Regex

### LIKE vs REGEXP vs SIMILAR TO

| Feature | `LIKE` | `REGEXP` | `SIMILAR TO` |
|---|---|---|---|
| Wildcards | `%` and `_` | Full regex | SQL + regex hybrid |
| Case sensitive | Depends on collation | Depends | Depends |
| Support | All databases | MySQL, PostgreSQL | PostgreSQL |

### REGEXP (MySQL)
```sql
SELECT * FROM users WHERE email REGEXP '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$';
SELECT * FROM products WHERE sku REGEXP '^[A-Z]{2}[0-9]{4}$';  -- Two letters then 4 digits
SELECT * FROM users WHERE phone REGEXP '^[0-9]{10}$';           -- 10 digit numbers
```

### SIMILAR TO (PostgreSQL)
```sql
-- SQL-style regex (uses | for OR, not |)
SELECT * FROM employees WHERE name SIMILAR TO '(Rahul|Priya|Amit)%';
SELECT * FROM codes WHERE code SIMILAR TO '[A-Z]{3}-[0-9]{4}';
```

### ~ Operator (PostgreSQL)
```sql
SELECT * FROM employees WHERE name ~ '^[A-M]';      -- Case-sensitive match
SELECT * FROM employees WHERE name ~* '^[A-M]';     -- Case-insensitive match (~*)
SELECT * FROM employees WHERE name !~ 'kumar';      -- Does NOT match
SELECT * FROM emails WHERE address !~* '@gmail\.com$'; -- Not a gmail
```

### Practical Regex Patterns

```sql
-- Validate email format
WHERE email ~ '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

-- Indian mobile numbers (10 digits starting with 6-9)
WHERE phone ~ '^[6-9][0-9]{9}$'

-- Alphanumeric only
WHERE code ~ '^[A-Za-z0-9]+$'

-- Starts with capital letter
WHERE name ~ '^[A-Z]'

-- Contains a number
WHERE description ~ '[0-9]'
```

**Example Problem:** Find all users whose email is NOT a valid format.
```sql
SELECT name, email
FROM users
WHERE email !~ '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
   OR email IS NULL;
```

---

## 13. JSON & Semi-Structured Data

### JSON Basics

**JSON** stores structured nested data in a text column. **JSONB** (PostgreSQL) stores it in a binary optimized format.

| | JSON | JSONB |
|---|---|---|
| Storage | Text (exact) | Binary (compressed) |
| Indexing | Limited | Full GIN index support |
| Write speed | Faster | Slightly slower |
| Read/query speed | Slower | Faster |
| Use when | Audit logs, exact text preservation | Querying, filtering, indexing |

### PostgreSQL — JSON Operators

```sql
-- Sample data
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    profile JSONB
);

INSERT INTO users (profile) VALUES
('{"name": "Rahul", "age": 28, "skills": ["SQL", "Python"], "address": {"city": "Delhi"}}');

-- -> returns JSON object/array
SELECT profile -> 'name' FROM users;           -- "Rahul" (as JSON)
SELECT profile -> 'address' -> 'city' FROM users; -- "Delhi"

-- ->> returns text
SELECT profile ->> 'name' FROM users;          -- Rahul (as text)

-- #> path operator
SELECT profile #> '{address, city}' FROM users;  -- "Delhi"
SELECT profile #>> '{address, city}' FROM users; -- Delhi (text)

-- Filter by JSON field
SELECT * FROM users WHERE profile ->> 'name' = 'Rahul';
SELECT * FROM users WHERE (profile ->> 'age')::INT > 25;

-- Array element
SELECT profile -> 'skills' -> 0 FROM users;  -- "SQL"
SELECT profile -> 'skills' ->> 1 FROM users; -- Python

-- Check if key exists
SELECT * FROM users WHERE profile ? 'age';

-- Check if JSON contains value
SELECT * FROM users WHERE profile @> '{"name": "Rahul"}';
```

### MySQL — JSON Functions

```sql
-- Create and insert
CREATE TABLE products (id INT PRIMARY KEY, details JSON);
INSERT INTO products VALUES (1, '{"name":"Laptop","price":75000,"tags":["electronics","portable"]}');

-- Extract
SELECT JSON_EXTRACT(details, '$.name') FROM products;       -- "Laptop"
SELECT details -> '$.name' FROM products;                   -- Shorthand (MySQL 5.7.9+)
SELECT details ->> '$.name' FROM products;                  -- Without quotes

-- Nested
SELECT JSON_EXTRACT(details, '$.tags[0]') FROM products;    -- "electronics"

-- Modify
UPDATE products SET details = JSON_SET(details, '$.price', 70000) WHERE id = 1;
UPDATE products SET details = JSON_INSERT(details, '$.stock', 100) WHERE id = 1;
UPDATE products SET details = JSON_REMOVE(details, '$.tags') WHERE id = 1;

-- Aggregate
SELECT JSON_ARRAYAGG(name) FROM employees;                  -- Build JSON array
SELECT JSON_OBJECTAGG(id, name) FROM employees;             -- Build JSON object
```

### Indexing JSON (PostgreSQL)
```sql
-- GIN index for @> (contains) and ? (exists) operators
CREATE INDEX idx_users_profile ON users USING GIN (profile);

-- Index specific path
CREATE INDEX idx_users_city ON users ((profile ->> 'city'));
```

**Example Problem:** Find all users from Delhi who have 'SQL' in their skills.
```sql
SELECT profile ->> 'name' AS name
FROM users
WHERE profile ->> 'city' = 'Delhi'
  AND profile -> 'skills' @> '"SQL"';
```

---

## 14. Window Functions

Window functions perform calculations across a set of rows **related to the current row** — without collapsing rows like GROUP BY.

**Syntax:**
```sql
function_name() OVER (
    PARTITION BY column    -- Optional: define "groups"
    ORDER BY column        -- Optional: ordering within window
    ROWS BETWEEN ...       -- Optional: frame specification
)
```

### Ranking Functions

```sql
SELECT
    name,
    dept_id,
    salary,
    ROW_NUMBER()   OVER (PARTITION BY dept_id ORDER BY salary DESC) AS row_num,
    RANK()         OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rank,
    DENSE_RANK()   OVER (PARTITION BY dept_id ORDER BY salary DESC) AS dense_rank,
    NTILE(4)       OVER (PARTITION BY dept_id ORDER BY salary DESC) AS quartile
FROM employees;
```

**Differences:**

| Function | Ties Handling | Gaps |
|---|---|---|
| `ROW_NUMBER` | Unique numbers (arbitrary tie-breaking) | No gaps |
| `RANK` | Same rank for ties | Gaps after ties (1,1,3) |
| `DENSE_RANK` | Same rank for ties | No gaps (1,1,2) |
| `NTILE(n)` | Divide into n buckets | n/a |

### Navigation Functions

```sql
SELECT
    order_date,
    amount,
    LAG(amount, 1)        OVER (ORDER BY order_date) AS prev_amount,
    LEAD(amount, 1)       OVER (ORDER BY order_date) AS next_amount,
    FIRST_VALUE(amount)   OVER (ORDER BY order_date) AS first_ever,
    LAST_VALUE(amount)    OVER (ORDER BY order_date
                                ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
                               ) AS last_ever
FROM orders;
```

### Aggregate Window Functions

```sql
SELECT
    order_date,
    amount,
    SUM(amount) OVER (ORDER BY order_date)    AS running_total,
    AVG(amount) OVER (PARTITION BY YEAR(order_date)) AS yearly_avg,
    SUM(amount) OVER (
        ORDER BY order_date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS rolling_7_day_sum
FROM orders;
```

### Frame Clauses

```sql
ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW   -- All previous rows + current
ROWS BETWEEN 2 PRECEDING AND 2 FOLLOWING           -- 5-row window
ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING   -- Current row to end
RANGE BETWEEN INTERVAL '7 days' PRECEDING AND CURRENT ROW  -- Date-based window
```

### EXCLUDE (PostgreSQL 13+)

```sql
SUM(amount) OVER (
    ORDER BY order_date
    ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING
    EXCLUDE CURRENT ROW           -- Exclude the current row
)
```

**Example Problem:** Rank employees by salary within each department, and also show what % their salary is of the department total.
```sql
SELECT
    name,
    dept_id,
    salary,
    RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS dept_rank,
    ROUND(100.0 * salary / SUM(salary) OVER (PARTITION BY dept_id), 2) AS pct_of_dept
FROM employees;
```

---

## 15. Analytical & Reporting SQL

### ROLLUP — Subtotals and Grand Total

```sql
SELECT dept_id, job_title, SUM(salary) AS total
FROM employees
GROUP BY ROLLUP(dept_id, job_title);
-- Gives: (dept, job), (dept, NULL=subtotal), (NULL, NULL=grand total)
```

### CUBE — All Combinations of Subtotals

```sql
SELECT region, product, SUM(sales) AS total
FROM sales_data
GROUP BY CUBE(region, product);
-- Gives subtotals for: (region,product), (region), (product), ()
```

### GROUPING SETS — Custom Grouping Combinations

```sql
SELECT region, product, year, SUM(sales)
FROM sales_data
GROUP BY GROUPING SETS (
    (region, product),  -- subtotal by region+product
    (year),             -- subtotal by year
    ()                  -- grand total
);
```

### FILTER on Aggregates

```sql
SELECT
    dept_id,
    COUNT(*) AS total_employees,
    COUNT(*) FILTER (WHERE salary > 70000) AS high_earners,
    AVG(salary) FILTER (WHERE hire_date > '2022-01-01') AS new_hire_avg_salary
FROM employees
GROUP BY dept_id;
```

### Percentiles

```sql
-- PERCENTILE_CONT: interpolates between values (continuous)
SELECT
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY salary) AS median_salary,
    PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY salary) AS p90_salary,
    PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY salary) AS median_disc
FROM employees;
-- PERCENTILE_DISC: picks an actual row value (discrete)
```

### MODE

```sql
SELECT MODE() WITHIN GROUP (ORDER BY dept_id) AS most_common_dept
FROM employees;
```

### Cohort Analysis Pattern

Tracks behavior of users grouped by their signup month.

```sql
WITH cohorts AS (
    SELECT
        user_id,
        DATE_TRUNC('month', created_at) AS cohort_month
    FROM users
),
activity AS (
    SELECT
        user_id,
        DATE_TRUNC('month', activity_date) AS activity_month
    FROM user_activity
)
SELECT
    c.cohort_month,
    a.activity_month,
    COUNT(DISTINCT c.user_id) AS active_users,
    EXTRACT(MONTH FROM AGE(a.activity_month, c.cohort_month)) AS months_since_signup
FROM cohorts c
JOIN activity a ON c.user_id = a.user_id
GROUP BY 1, 2
ORDER BY 1, 2;
```

### Funnel Analysis Pattern

```sql
SELECT
    COUNT(*) AS visited_site,
    COUNT(*) FILTER (WHERE signed_up_at IS NOT NULL) AS signed_up,
    COUNT(*) FILTER (WHERE first_purchase_at IS NOT NULL) AS purchased,
    COUNT(*) FILTER (WHERE second_purchase_at IS NOT NULL) AS repeat_buyer
FROM users;
```

### Retention Analysis Pattern

```sql
WITH first_order AS (
    SELECT customer_id, MIN(order_date) AS first_order_date FROM orders GROUP BY 1
),
monthly_orders AS (
    SELECT customer_id, DATE_TRUNC('month', order_date) AS order_month FROM orders
)
SELECT
    f.first_order_date AS cohort,
    m.order_month,
    COUNT(DISTINCT m.customer_id) AS retained_customers
FROM first_order f
JOIN monthly_orders m ON f.customer_id = m.customer_id
GROUP BY 1, 2
ORDER BY 1, 2;
```

**Example Problem:** Find the 90th percentile salary and median salary across the entire company, split by department.
```sql
SELECT
    dept_id,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY salary) AS median,
    PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY salary) AS p90
FROM employees
GROUP BY dept_id;
```

---

## 16. CTEs (Common Table Expressions)

### Basic WITH Clause

```sql
WITH dept_stats AS (
    SELECT dept_id, AVG(salary) AS avg_sal, COUNT(*) AS headcount
    FROM employees
    GROUP BY dept_id
)
SELECT e.name, e.salary, d.avg_sal, e.salary - d.avg_sal AS diff_from_avg
FROM employees e
JOIN dept_stats d ON e.dept_id = d.dept_id;
```

### Multiple Chained CTEs

```sql
WITH
sales_2024 AS (
    SELECT product_id, SUM(amount) AS total FROM orders WHERE YEAR(order_date) = 2024 GROUP BY 1
),
sales_2023 AS (
    SELECT product_id, SUM(amount) AS total FROM orders WHERE YEAR(order_date) = 2023 GROUP BY 1
),
comparison AS (
    SELECT
        s4.product_id,
        s4.total AS sales_2024,
        s3.total AS sales_2023,
        s4.total - s3.total AS growth
    FROM sales_2024 s4
    LEFT JOIN sales_2023 s3 ON s4.product_id = s3.product_id
)
SELECT * FROM comparison WHERE growth > 0 ORDER BY growth DESC;
```

### Recursive CTE

Recursive CTEs reference themselves — useful for hierarchies and trees.

```sql
-- Traverse org chart (employee → manager chain)
WITH RECURSIVE org_chart AS (
    -- Base case: top-level employees (no manager)
    SELECT emp_id, name, manager_id, 1 AS level
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    -- Recursive case: employees who report to already-found employees
    SELECT e.emp_id, e.name, e.manager_id, oc.level + 1
    FROM employees e
    JOIN org_chart oc ON e.manager_id = oc.emp_id
)
SELECT emp_id, name, level FROM org_chart ORDER BY level;
```

```sql
-- Generate date series (PostgreSQL)
WITH RECURSIVE date_series AS (
    SELECT '2024-01-01'::DATE AS dt
    UNION ALL
    SELECT dt + INTERVAL '1 day' FROM date_series WHERE dt < '2024-12-31'
)
SELECT dt FROM date_series;
```

### CTE vs Subquery vs Temp Table vs View

| | CTE | Subquery | Temp Table | View |
|---|---|---|---|---|
| **Reusability** | Within query | Only inline | Across queries in session | Across queries |
| **Readability** | High | Low (nested) | Medium | High |
| **Persists?** | No | No | Session only | Yes (until dropped) |
| **Indexable?** | No | No | Yes | Only if materialized |
| **Recursive?** | Yes | No | No | No |
| **Best for** | Complex multi-step queries | Simple one-time filters | Staging large intermediate data | Reusable saved queries |

**Example Problem:** Find all employees who are direct or indirect reports of the CEO (emp_id = 1).
```sql
WITH RECURSIVE reports AS (
    SELECT emp_id, name, manager_id FROM employees WHERE manager_id = 1
    UNION ALL
    SELECT e.emp_id, e.name, e.manager_id
    FROM employees e
    JOIN reports r ON e.manager_id = r.emp_id
)
SELECT * FROM reports;
```

---

## 17. Temp Tables & Table Variables

### CREATE TEMP TABLE

```sql
-- PostgreSQL / MySQL
CREATE TEMP TABLE high_earners AS
SELECT emp_id, name, salary
FROM employees
WHERE salary > 80000;

-- SQL Server
SELECT emp_id, name, salary
INTO #high_earners
FROM employees
WHERE salary > 80000;
```

### INSERT INTO ... SELECT

```sql
CREATE TEMP TABLE dept_summary (
    dept_id INT,
    headcount INT,
    avg_salary DECIMAL(10,2)
);

INSERT INTO dept_summary (dept_id, headcount, avg_salary)
SELECT dept_id, COUNT(*), AVG(salary)
FROM employees
GROUP BY dept_id;
```

### When to Use Temp Tables

- When you need to **reuse a large intermediate result** multiple times in different queries
- When you need to **add an index** to the intermediate result
- When **recursive CTEs** or complex multi-step processing require staging
- When query planner is not optimizing CTEs well

### CTE vs Temp Table — Decision

```
Is the intermediate result used more than once in the same query?
→ Yes: CTE (cleaner)

Is the intermediate result large AND needs an index?
→ Yes: Temp Table

Does the result need to persist across multiple queries in a session?
→ Yes: Temp Table

Is this a simple one-step transformation?
→ Subquery or CTE
```

**Example Problem:** Create a report of department-wise bonus eligibility (eligible if avg performance > 4.0 and headcount > 5), then join back with employee details.
```sql
CREATE TEMP TABLE eligible_depts AS
SELECT dept_id
FROM employees
GROUP BY dept_id
HAVING AVG(performance_score) > 4.0 AND COUNT(*) > 5;

SELECT e.name, e.salary, e.salary * 0.10 AS bonus
FROM employees e
JOIN eligible_depts ed ON e.dept_id = ed.dept_id;

DROP TABLE eligible_depts;
```

---

## 18. Indexes

### What is an Index?

An index is a **separate data structure** that allows the database to find rows quickly without scanning every row (full table scan).

Think of it like a book's index — instead of reading every page, you jump directly to the right page.

### B-Tree Index (Default)

Most indexes use a B-Tree structure. It keeps data sorted, enabling:
- Equality: `WHERE id = 5`
- Range: `WHERE salary BETWEEN 50000 AND 80000`
- Sorting: `ORDER BY name`
- Prefix search: `WHERE name LIKE 'Rahul%'`

### Creating Indexes

```sql
-- Basic index
CREATE INDEX idx_employees_dept ON employees(dept_id);

-- Unique index
CREATE UNIQUE INDEX idx_users_email ON users(email);

-- Composite index (column order matters!)
CREATE INDEX idx_orders_cust_date ON orders(customer_id, order_date);

-- Partial index (index only a subset of rows)
CREATE INDEX idx_active_users ON users(email) WHERE active = TRUE;

-- Covering index (include extra columns to avoid table lookup)
CREATE INDEX idx_emp_sal ON employees(dept_id) INCLUDE (salary, name);
```

### Advanced Index Types (PostgreSQL)

| Type | Best For | Use Case |
|---|---|---|
| **B-Tree** | Equality, range, sort | General purpose (default) |
| **Hash** | Equality only | `WHERE id = ?` at high speed |
| **GIN** | Arrays, JSON, full-text | `@>`, `?`, `@@` operators |
| **GiST** | Geometric, full-text | Spatial data, fuzzy match |
| **BRIN** | Very large tables with natural ordering | Date columns in append-only tables |

```sql
-- GIN index for JSON / full-text
CREATE INDEX idx_profile ON users USING GIN (profile);

-- GiST for geometry
CREATE INDEX idx_location ON places USING GiST (coordinates);

-- BRIN for large append-only tables (very small size)
CREATE INDEX idx_log_date ON logs USING BRIN (created_at);
```

### When Indexes HELP vs HURT

| Indexes HELP | Indexes HURT |
|---|---|
| Columns in WHERE clauses | Tables with heavy INSERT/UPDATE/DELETE |
| FK columns | Very small tables (full scan is faster) |
| Columns used in JOINs | Low-cardinality columns (gender, boolean) |
| Columns in ORDER BY | Columns updated frequently |
| Columns in GROUP BY | Too many indexes → write overhead |

### EXPLAIN / EXPLAIN ANALYZE

```sql
-- Shows query plan (estimated)
EXPLAIN SELECT * FROM employees WHERE dept_id = 3;

-- Runs query AND shows actual plan with timing
EXPLAIN ANALYZE SELECT * FROM employees WHERE dept_id = 3;
```

**Key terms to look for:**
- `Seq Scan` = full table scan (bad for large tables)
- `Index Scan` = using index (good)
- `Index Only Scan` = covering index used (best)
- `Nested Loop / Hash Join / Merge Join` = join strategies
- `cost=` and `actual time=` = performance numbers

### Index Bloat

Over time, indexes accumulate dead rows (from updates/deletes). Rebuild periodically:

```sql
REINDEX INDEX idx_employees_dept;       -- PostgreSQL
ALTER INDEX idx_employees_dept REBUILD; -- SQL Server
OPTIMIZE TABLE employees;               -- MySQL (rebuilds all indexes)
```

**Example Problem:** You have a 10-million-row orders table. Queries filtering by `customer_id` and `status` are slow.
```sql
-- Composite index for combined filter
CREATE INDEX idx_orders_cust_status ON orders(customer_id, status);

-- If you often SELECT order_date too, make it covering
CREATE INDEX idx_orders_cust_status_cov ON orders(customer_id, status) INCLUDE (order_date, amount);
```

---

## 19. Views

### Regular View

A view is a **saved SELECT query** that acts like a virtual table.

```sql
CREATE VIEW active_employees AS
SELECT emp_id, name, email, dept_id, salary
FROM employees
WHERE active = TRUE;

-- Use it like a table
SELECT * FROM active_employees WHERE dept_id = 2;

-- Drop view
DROP VIEW active_employees;
```

### View with JOIN

```sql
CREATE VIEW employee_details AS
SELECT
    e.emp_id, e.name, e.salary,
    d.dept_name, m.name AS manager_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
LEFT JOIN employees m ON e.manager_id = m.emp_id;
```

### Updatable Views

A view is updatable if it:
- References a single table
- Does not use DISTINCT, GROUP BY, HAVING, UNION, aggregates, or subqueries

```sql
CREATE VIEW junior_employees AS
SELECT * FROM employees WHERE salary < 50000;

UPDATE junior_employees SET salary = 52000 WHERE emp_id = 5;
-- This actually updates the employees table
```

### Materialized Views (PostgreSQL)

A materialized view stores the query **result physically**. It's not real-time — must be refreshed.

```sql
CREATE MATERIALIZED VIEW dept_stats AS
SELECT dept_id, COUNT(*) AS headcount, AVG(salary) AS avg_salary
FROM employees
GROUP BY dept_id;

-- Refresh when data changes
REFRESH MATERIALIZED VIEW dept_stats;

-- Non-blocking refresh (requires unique index on the mat view)
REFRESH MATERIALIZED VIEW CONCURRENTLY dept_stats;

-- Add index on materialized view (unlike regular views)
CREATE INDEX idx_dept_stats ON dept_stats(dept_id);
```

### When to Use Views

| Use Case | View Type |
|---|---|
| Simplify complex JOINs for app layer | Regular View |
| Row-level security (restrict columns/rows) | Regular View |
| Pre-aggregated report that doesn't change often | Materialized View |
| Dashboard with heavy GROUP BY on millions of rows | Materialized View |
| Real-time data needed | Regular View |

---

## 20. Partitioning

### What is Partitioning?

Partitioning splits a large table into smaller physical pieces while still appearing as one table to queries. The database only reads the relevant partition — this is called **partition pruning**.

### Range Partitioning — by a range of values

```sql
-- PostgreSQL
CREATE TABLE orders (
    order_id INT,
    order_date DATE,
    amount DECIMAL
) PARTITION BY RANGE (order_date);

CREATE TABLE orders_2022 PARTITION OF orders FOR VALUES FROM ('2022-01-01') TO ('2023-01-01');
CREATE TABLE orders_2023 PARTITION OF orders FOR VALUES FROM ('2023-01-01') TO ('2024-01-01');
CREATE TABLE orders_2024 PARTITION OF orders FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');
```

### List Partitioning — by discrete values

```sql
CREATE TABLE customers (
    id INT,
    region VARCHAR(20),
    name VARCHAR(100)
) PARTITION BY LIST (region);

CREATE TABLE customers_north PARTITION OF customers FOR VALUES IN ('Delhi', 'Punjab', 'UP');
CREATE TABLE customers_south PARTITION OF customers FOR VALUES IN ('Tamil Nadu', 'Kerala', 'Karnataka');
```

### Hash Partitioning — even distribution

```sql
CREATE TABLE user_events (
    user_id INT,
    event_type VARCHAR(50),
    event_time TIMESTAMP
) PARTITION BY HASH (user_id);

CREATE TABLE user_events_0 PARTITION OF user_events FOR VALUES WITH (MODULUS 4, REMAINDER 0);
CREATE TABLE user_events_1 PARTITION OF user_events FOR VALUES WITH (MODULUS 4, REMAINDER 1);
CREATE TABLE user_events_2 PARTITION OF user_events FOR VALUES WITH (MODULUS 4, REMAINDER 2);
CREATE TABLE user_events_3 PARTITION OF user_events FOR VALUES WITH (MODULUS 4, REMAINDER 3);
```

### When to Partition

- Table has **100M+ rows** and growing
- Queries almost always filter by date or region
- You want fast **bulk deletes** (just drop a partition)
- Archiving old data (detach old partition)

### Partition Pruning

When you filter by the partition key, the DB only reads relevant partitions:

```sql
-- This query ONLY reads the orders_2024 partition
SELECT * FROM orders WHERE order_date BETWEEN '2024-01-01' AND '2024-12-31';
```

---

## 21. Transactions & ACID

### What is a Transaction?

A transaction is a group of SQL statements that execute as a single unit. Either ALL succeed or NONE do.

```sql
BEGIN;  -- or START TRANSACTION

UPDATE accounts SET balance = balance - 5000 WHERE account_id = 101;
UPDATE accounts SET balance = balance + 5000 WHERE account_id = 202;

COMMIT;   -- Save all changes
-- OR
ROLLBACK; -- Undo all changes
```

### SAVEPOINT — Partial Rollback

```sql
BEGIN;

INSERT INTO orders VALUES (1, 'Order A');
SAVEPOINT sp1;

INSERT INTO orders VALUES (2, 'Order B');  -- This one fails validation
ROLLBACK TO SAVEPOINT sp1;                 -- Undo only Order B

INSERT INTO orders VALUES (3, 'Order C');
COMMIT;  -- Only Order A and C are saved
```

### ACID Properties

| Property | Meaning | Example |
|---|---|---|
| **Atomicity** | All or nothing | Money transfer: either both debit and credit happen, or neither |
| **Consistency** | Database stays in valid state | Balance can't go below 0 if constraint exists |
| **Isolation** | Concurrent transactions don't see each other's partial work | Two users booking the last seat don't both get it |
| **Durability** | Committed data survives crashes | After COMMIT, data persists even if server crashes |

### Isolation Levels

| Level | Dirty Read | Non-Repeatable Read | Phantom Read |
|---|---|---|---|
| `READ UNCOMMITTED` | ✅ Possible | ✅ Possible | ✅ Possible |
| `READ COMMITTED` | ❌ Prevented | ✅ Possible | ✅ Possible |
| `REPEATABLE READ` | ❌ Prevented | ❌ Prevented | ✅ Possible |
| `SERIALIZABLE` | ❌ Prevented | ❌ Prevented | ❌ Prevented |

```sql
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
-- your queries
COMMIT;
```

**Terms explained:**
- **Dirty Read:** Reading uncommitted data from another transaction
- **Non-Repeatable Read:** Same row gives different values if read twice (other transaction updated it)
- **Phantom Read:** A re-executed query returns new rows (other transaction inserted)

### Deadlocks

A deadlock occurs when two transactions each wait for the other to release a lock.

```
Transaction A holds lock on Row 1, wants Row 2
Transaction B holds lock on Row 2, wants Row 1
→ Deadlock!
```

**How to avoid:**
- Always access tables/rows in the same order
- Keep transactions short
- Use lower isolation levels where possible
- Use `SELECT ... FOR UPDATE` explicitly when planning to update

**Example Problem:** Transfer ₹10,000 from account 101 to account 202, ensuring atomicity.
```sql
BEGIN;
UPDATE accounts SET balance = balance - 10000 WHERE account_id = 101 AND balance >= 10000;
-- Check that update actually happened (1 row affected), else rollback
UPDATE accounts SET balance = balance + 10000 WHERE account_id = 202;
COMMIT;
```

---

## 22. Stored Procedures & Functions

### User-Defined Function (UDF)

Functions return a value and can be used inside SELECT.

```sql
-- PostgreSQL
CREATE OR REPLACE FUNCTION get_grade(p_salary DECIMAL)
RETURNS VARCHAR AS $$
BEGIN
    RETURN CASE
        WHEN p_salary < 50000 THEN 'Junior'
        WHEN p_salary < 80000 THEN 'Mid'
        WHEN p_salary < 120000 THEN 'Senior'
        ELSE 'Executive'
    END;
END;
$$ LANGUAGE plpgsql;

-- Usage
SELECT name, salary, get_grade(salary) AS grade FROM employees;
```

### Stored Procedure

Procedures can perform actions (INSERT, UPDATE), use control flow, and don't need to return a value.

```sql
-- PostgreSQL
CREATE OR REPLACE PROCEDURE give_raise(p_dept_id INT, p_pct DECIMAL)
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE employees
    SET salary = salary * (1 + p_pct / 100)
    WHERE dept_id = p_dept_id;

    RAISE NOTICE 'Raise applied to dept %', p_dept_id;
END;
$$;

-- Call it
CALL give_raise(3, 10);  -- 10% raise to dept 3
```

### MySQL Syntax

```sql
DELIMITER $$
CREATE PROCEDURE give_raise(IN dept_id INT, IN pct DECIMAL(5,2))
BEGIN
    UPDATE employees
    SET salary = salary * (1 + pct/100)
    WHERE dept_id = dept_id;
END$$
DELIMITER ;

CALL give_raise(3, 10);
```

### Procedure vs Function

| | Function | Procedure |
|---|---|---|
| Returns value | Yes (required) | Optional (OUT params) |
| Called in SELECT | Yes | No |
| Can use transactions | No (in most DBs) | Yes |
| DML (INSERT/UPDATE) | Restricted | Yes |
| Use when | Reusable calculations | Multi-step business logic |

**Example Problem:** Create a function that returns total order value for a given customer.
```sql
CREATE OR REPLACE FUNCTION customer_total(p_customer_id INT)
RETURNS DECIMAL AS $$
    SELECT COALESCE(SUM(amount), 0)
    FROM orders
    WHERE customer_id = p_customer_id;
$$ LANGUAGE SQL;

SELECT name, customer_total(customer_id) AS lifetime_value
FROM customers
ORDER BY lifetime_value DESC;
```

---

## 23. Query Optimization

### How the Query Planner Works

1. **Parse** SQL → Abstract Syntax Tree
2. **Plan** → Enumerate possible execution strategies (join order, index use)
3. **Optimize** → Estimate cost of each plan using table statistics
4. **Execute** → Run the cheapest plan

### Reading EXPLAIN Output

```sql
EXPLAIN ANALYZE
SELECT e.name, d.dept_name
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
WHERE e.salary > 70000;
```

Sample output:
```
Hash Join  (cost=1.09..15.27 rows=7 width=64) (actual time=0.156..0.245 rows=7)
  Hash Cond: (e.dept_id = d.dept_id)
  -> Seq Scan on employees e  (cost=0.00..14.00 rows=7 width=...)
       Filter: (salary > 70000)
  -> Hash  (cost=1.05..1.05 rows=3 width=...)
       -> Seq Scan on departments d
```

### Query Rewriting Techniques

```sql
-- ❌ Function on indexed column kills index usage
WHERE YEAR(hire_date) = 2023

-- ✅ Rewrite as range condition
WHERE hire_date BETWEEN '2023-01-01' AND '2023-12-31'

-- ❌ OR can prevent index use
WHERE dept_id = 1 OR dept_id = 2

-- ✅ Use IN
WHERE dept_id IN (1, 2)

-- ❌ Wildcard at the start
WHERE name LIKE '%kumar'

-- ✅ Prefix search uses index
WHERE name LIKE 'kumar%'

-- ❌ SELECT * brings unnecessary data
SELECT * FROM employees WHERE dept_id = 3

-- ✅ Select only needed columns
SELECT name, email FROM employees WHERE dept_id = 3

-- ❌ Correlated subquery runs once per row
WHERE salary > (SELECT AVG(salary) FROM employees WHERE dept_id = e.dept_id)

-- ✅ Pre-aggregate with JOIN or window function
WITH avg_salaries AS (SELECT dept_id, AVG(salary) AS avg_sal FROM employees GROUP BY dept_id)
SELECT e.* FROM employees e JOIN avg_salaries a ON e.dept_id = a.dept_id WHERE e.salary > a.avg_sal
```

### N+1 Problem

The N+1 problem: fetching 1 list then N individual queries to get related data.

```sql
-- ❌ N+1: one query per employee to get department name
-- (done in application code, equivalent to):
SELECT * FROM employees;  -- returns 100 rows
-- then for each employee:
SELECT dept_name FROM departments WHERE dept_id = ?;  -- 100 separate queries

-- ✅ Fix: JOIN to fetch everything in one query
SELECT e.name, d.dept_name
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id;
```

### Covering Index Strategy

A covering index includes all columns needed by a query — no need to touch the main table (index-only scan).

```sql
-- Query needs: dept_id (filter), name, salary (output)
CREATE INDEX idx_covering ON employees(dept_id) INCLUDE (name, salary);
-- Now the query can be satisfied entirely from the index
```

### Stats & Vacuuming (PostgreSQL)

The query planner uses table statistics to estimate row counts. Stale stats = bad plans.

```sql
ANALYZE employees;          -- Update statistics
VACUUM employees;           -- Reclaim dead row space
VACUUM ANALYZE employees;   -- Both at once
```

Auto-vacuum runs periodically but for fast-changing tables, run manually.

### Performance Pitfalls

| Pitfall | Fix |
|---|---|
| `SELECT *` | Select only needed columns |
| Functions on indexed columns in WHERE | Rewrite as range or computed column |
| `LIKE '%term'` | Use full-text search instead |
| Missing indexes on FK columns | Always index FK columns |
| Correlated subqueries | Rewrite with JOIN or window function |
| Too many indexes | Index only what's queried |
| Implicit type casting in WHERE | Ensure column and value types match |

---

## 24. Security & Permissions

### GRANT and REVOKE

```sql
-- Grant SELECT on a table
GRANT SELECT ON employees TO reporting_user;

-- Grant multiple privileges
GRANT SELECT, INSERT, UPDATE ON orders TO app_user;

-- Grant on all tables in schema
GRANT SELECT ON ALL TABLES IN SCHEMA public TO readonly_user;

-- Grant to a role
GRANT SELECT ON employees TO role_analyst;

-- Revoke
REVOKE INSERT ON orders FROM app_user;
REVOKE ALL PRIVILEGES ON employees FROM old_user;
```

### Roles & Privileges

```sql
-- Create role
CREATE ROLE analyst;
CREATE ROLE app_writer;

-- Grant privileges to role
GRANT SELECT ON ALL TABLES IN SCHEMA public TO analyst;
GRANT SELECT, INSERT, UPDATE, DELETE ON orders TO app_writer;

-- Assign role to user
GRANT analyst TO john_doe;
GRANT app_writer TO service_account;

-- Create user with login
CREATE USER john_doe WITH PASSWORD 'secret123';
```

### Row-Level Security (PostgreSQL)

Restrict rows a user can see within a table.

```sql
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;

-- Users can only see their own orders
CREATE POLICY user_orders_policy ON orders
FOR SELECT
USING (customer_id = current_user_id());  -- custom function returning logged-in user's ID

-- Bypass for admins
ALTER TABLE orders FORCE ROW LEVEL SECURITY;
GRANT BYPASS RLS TO admin_role;
```

### SQL Injection — and How to Prevent It

**What it is:** Attackers inject SQL code through user input to manipulate queries.

```sql
-- Vulnerable (application builds query string directly)
query = "SELECT * FROM users WHERE username = '" + user_input + "'";
-- If user_input = "' OR '1'='1" → returns ALL users!
-- If user_input = "'; DROP TABLE users; --" → deletes table!
```

**Prevention — Parameterized Queries:**

```sql
-- Python (psycopg2)
cursor.execute("SELECT * FROM users WHERE username = %s", (user_input,))

-- Node.js (pg)
client.query("SELECT * FROM users WHERE username = $1", [userInput])

-- Java (PreparedStatement)
stmt = conn.prepareStatement("SELECT * FROM users WHERE username = ?");
stmt.setString(1, userInput);
```

**Other protections:**
- Principle of least privilege (app DB user should only have needed permissions)
- Use views to limit column access
- Never display raw error messages to users
- Input validation (whitelist allowed characters)

---

## 25. Data Import / Export

### PostgreSQL — COPY

```sql
-- Import CSV into table
COPY employees (name, email, salary, hire_date)
FROM '/path/to/employees.csv'
WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',');

-- Export table to CSV
COPY employees TO '/path/to/export.csv'
WITH (FORMAT CSV, HEADER TRUE);

-- Export query result
COPY (SELECT name, salary FROM employees WHERE dept_id = 3)
TO '/path/to/dept3.csv'
WITH (FORMAT CSV, HEADER TRUE);

-- From client (no server file access needed)
\COPY employees FROM 'local_file.csv' WITH (FORMAT CSV, HEADER);
```

### MySQL — LOAD DATA INFILE

```sql
LOAD DATA INFILE '/path/to/employees.csv'
INTO TABLE employees
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS  -- Skip header
(name, email, salary, @hire_date)
SET hire_date = STR_TO_DATE(@hire_date, '%Y-%m-%d');

-- Export to CSV (MySQL)
SELECT * FROM employees
INTO OUTFILE '/path/to/export.csv'
FIELDS TERMINATED BY ',' ENCLOSED BY '"'
LINES TERMINATED BY '\n';
```

### SQL Server — BULK INSERT

```sql
BULK INSERT employees
FROM 'C:\data\employees.csv'
WITH (
    FIRSTROW = 2,           -- Skip header
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    TABLOCK
);
```

### Best Practices for Bulk Operations

```sql
-- Disable indexes before bulk insert, re-enable after
ALTER INDEX ALL ON employees DISABLE;
-- ... bulk insert ...
ALTER INDEX ALL ON employees REBUILD;

-- Use transactions for large inserts in batches
BEGIN;
INSERT INTO large_table SELECT * FROM staging WHERE batch_id = 1;
COMMIT;

-- Temporarily disable FK checks (MySQL)
SET FOREIGN_KEY_CHECKS = 0;
-- ... bulk insert ...
SET FOREIGN_KEY_CHECKS = 1;
```

---

## 26. Patterns & Templates

### Find Duplicates
```sql
-- Problem: Find duplicate emails in the users table
SELECT email, COUNT(*) AS occurrences
FROM users
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY occurrences DESC;
```

### Delete Duplicates (Keep One)
```sql
-- Problem: Keep only the row with the lowest ID per email
DELETE FROM users
WHERE id NOT IN (
    SELECT MIN(id) FROM users GROUP BY email
);

-- PostgreSQL (using CTE)
WITH ranked AS (
    SELECT id, ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS rn
    FROM users
)
DELETE FROM users WHERE id IN (SELECT id FROM ranked WHERE rn > 1);
```

### Nth Highest Value
```sql
-- Problem: Find the 3rd highest salary
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 2;

-- Using DENSE_RANK (handles ties correctly)
SELECT salary FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
    FROM employees
) ranked
WHERE rnk = 3;
```

### Running Total / Cumulative Sum
```sql
-- Problem: Show cumulative sales day by day
SELECT
    order_date,
    daily_sales,
    SUM(daily_sales) OVER (ORDER BY order_date) AS cumulative_sales
FROM (
    SELECT order_date, SUM(amount) AS daily_sales
    FROM orders
    GROUP BY order_date
) daily;
```

### Year-over-Year Comparison
```sql
-- Problem: Compare monthly revenue this year vs last year
SELECT
    MONTH(order_date) AS month,
    SUM(CASE WHEN YEAR(order_date) = 2024 THEN amount ELSE 0 END) AS revenue_2024,
    SUM(CASE WHEN YEAR(order_date) = 2023 THEN amount ELSE 0 END) AS revenue_2023,
    SUM(CASE WHEN YEAR(order_date) = 2024 THEN amount ELSE 0 END) -
    SUM(CASE WHEN YEAR(order_date) = 2023 THEN amount ELSE 0 END) AS yoy_growth
FROM orders
WHERE YEAR(order_date) IN (2023, 2024)
GROUP BY MONTH(order_date)
ORDER BY month;
```

### Pivot Table
```sql
-- Problem: Show sales per product per quarter in a grid
SELECT
    product_id,
    SUM(CASE WHEN quarter = 'Q1' THEN amount ELSE 0 END) AS Q1,
    SUM(CASE WHEN quarter = 'Q2' THEN amount ELSE 0 END) AS Q2,
    SUM(CASE WHEN quarter = 'Q3' THEN amount ELSE 0 END) AS Q3,
    SUM(CASE WHEN quarter = 'Q4' THEN amount ELSE 0 END) AS Q4
FROM (
    SELECT product_id, amount,
           CONCAT('Q', QUARTER(order_date)) AS quarter
    FROM orders
) pivoted
GROUP BY product_id;
```

### Upsert — INSERT ... ON CONFLICT
```sql
-- Problem: Insert a user, update if email already exists
-- PostgreSQL
INSERT INTO users (email, name, last_login)
VALUES ('rahul@example.com', 'Rahul', NOW())
ON CONFLICT (email)
DO UPDATE SET
    name = EXCLUDED.name,
    last_login = EXCLUDED.last_login;

-- MySQL
INSERT INTO users (email, name, last_login)
VALUES ('rahul@example.com', 'Rahul', NOW())
ON DUPLICATE KEY UPDATE
    name = VALUES(name),
    last_login = VALUES(last_login);
```

### Pagination Template
```sql
-- Problem: Page 3 of results, 20 per page
SELECT * FROM products
ORDER BY product_id
LIMIT 20 OFFSET 40;  -- OFFSET = (page - 1) * page_size

-- Keyset pagination (faster for deep pages)
SELECT * FROM products
WHERE product_id > :last_seen_id
ORDER BY product_id
LIMIT 20;
```

### Hierarchical / Tree Data
```sql
-- Problem: Get full org hierarchy under a manager
WITH RECURSIVE hierarchy AS (
    SELECT emp_id, name, manager_id, 0 AS depth, name::TEXT AS path
    FROM employees WHERE emp_id = :root_id

    UNION ALL

    SELECT e.emp_id, e.name, e.manager_id, h.depth + 1,
           h.path || ' > ' || e.name
    FROM employees e
    JOIN hierarchy h ON e.manager_id = h.emp_id
)
SELECT emp_id, name, depth, path FROM hierarchy ORDER BY path;
```

### Latest Record Per Group
```sql
-- Problem: Get the most recent order per customer
SELECT DISTINCT ON (customer_id) *
FROM orders
ORDER BY customer_id, order_date DESC;   -- PostgreSQL

-- Universal approach
SELECT o.*
FROM orders o
JOIN (
    SELECT customer_id, MAX(order_date) AS latest
    FROM orders GROUP BY customer_id
) latest_orders ON o.customer_id = latest_orders.customer_id
                AND o.order_date = latest_orders.latest;
```

### Gap Detection Pattern
```sql
-- Problem: Find missing order IDs in a sequence
SELECT t1.order_id + 1 AS gap_start
FROM orders t1
LEFT JOIN orders t2 ON t1.order_id + 1 = t2.order_id
WHERE t2.order_id IS NULL
  AND t1.order_id < (SELECT MAX(order_id) FROM orders);
```

### Slowly Changing Dimensions (SCD Type 2)
```sql
-- Track historical changes to employee salary over time
CREATE TABLE employee_history (
    id         SERIAL PRIMARY KEY,
    emp_id     INT,
    salary     DECIMAL,
    valid_from DATE NOT NULL,
    valid_to   DATE,           -- NULL means currently active
    is_current BOOLEAN
);

-- Query current record
SELECT * FROM employee_history WHERE emp_id = 5 AND is_current = TRUE;

-- Query what salary was on a specific date
SELECT * FROM employee_history
WHERE emp_id = 5
  AND valid_from <= '2023-06-01'
  AND (valid_to > '2023-06-01' OR valid_to IS NULL);
```

### Time-Series Queries
```sql
-- Problem: Show daily signups for last 30 days, including days with 0 signups
WITH date_spine AS (
    SELECT generate_series(
        CURRENT_DATE - INTERVAL '29 days',
        CURRENT_DATE,
        INTERVAL '1 day'
    )::DATE AS dt
),
daily_signups AS (
    SELECT DATE(created_at) AS dt, COUNT(*) AS signups
    FROM users
    WHERE created_at >= CURRENT_DATE - INTERVAL '29 days'
    GROUP BY 1
)
SELECT d.dt, COALESCE(s.signups, 0) AS signups
FROM date_spine d
LEFT JOIN daily_signups s ON d.dt = s.dt
ORDER BY d.dt;
```

### Sessionization Pattern
```sql
-- Problem: Group user events into sessions (30-min inactivity = new session)
WITH events_with_gap AS (
    SELECT
        user_id,
        event_time,
        LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) AS prev_event_time,
        CASE
            WHEN event_time - LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time)
                 > INTERVAL '30 minutes' THEN 1
            ELSE 0
        END AS is_new_session
    FROM user_events
),
sessions AS (
    SELECT *,
           SUM(is_new_session) OVER (PARTITION BY user_id ORDER BY event_time) AS session_id
    FROM events_with_gap
)
SELECT user_id, session_id, MIN(event_time) AS session_start, MAX(event_time) AS session_end,
       COUNT(*) AS event_count
FROM sessions
GROUP BY user_id, session_id;
```

---

## 27. Quick Reference

### SQL Clause Execution Order

Memorize this — it's the order SQL **logically** processes your query:

```
1. FROM          -- Which tables?
2. JOIN          -- Combine tables
3. WHERE         -- Filter rows (before grouping)
4. GROUP BY      -- Group rows
5. HAVING        -- Filter groups (after grouping)
6. SELECT        -- Choose columns (aliases defined here)
7. DISTINCT      -- Remove duplicates
8. ORDER BY      -- Sort (can use aliases from SELECT)
9. LIMIT/OFFSET  -- Paginate
```

> ⚠️ This is why you **cannot** use SELECT aliases in WHERE — WHERE runs before SELECT.

### Operator Precedence

From highest to lowest:
```
1. ()              -- Parentheses (always first)
2. * / %           -- Multiplication, Division, Modulo
3. + -             -- Addition, Subtraction
4. =, !=, <, >, <=, >=, LIKE, IN, BETWEEN, IS NULL  -- Comparisons
5. NOT             -- Logical NOT
6. AND             -- Logical AND
7. OR              -- Logical OR
```

### JOIN Decision Flowchart

```
Need data from multiple tables?
│
├─ Want ONLY rows with matches in BOTH tables?
│   └─ INNER JOIN
│
├─ Want ALL rows from the LEFT table?
│   ├─ Some right-side rows may not match → LEFT JOIN
│   └─ Want LEFT rows with NO match at all → LEFT JOIN ... WHERE right.id IS NULL (anti-join)
│
├─ Want ALL rows from BOTH tables?
│   └─ FULL OUTER JOIN
│
├─ Need every combination of rows?
│   └─ CROSS JOIN
│
├─ Table references itself (hierarchy)?
│   └─ SELF JOIN
│
└─ Need row-by-row correlated subquery in FROM?
    └─ LATERAL JOIN
```

### NULL Behavior Summary

```sql
NULL = NULL     → NULL  (use IS NULL)
NULL != NULL    → NULL  (use IS NOT NULL)
NULL + anything → NULL
NULL AND TRUE   → NULL
NULL AND FALSE  → FALSE   ← exception!
NULL OR TRUE    → TRUE    ← exception!
COUNT(col)      → skips NULLs
SUM/AVG(col)    → skips NULLs
GROUP BY NULL   → NULLs grouped together
ORDER BY col    → NULLs sort first (PostgreSQL) or last (MySQL)
NOT IN (list with NULL) → returns no rows!
```

### Dialect Differences — Side-by-Side

| Feature | PostgreSQL | MySQL | SQL Server | Oracle | SQLite |
|---|---|---|---|---|---|
| Auto-increment | `SERIAL` / `GENERATED ALWAYS AS IDENTITY` | `AUTO_INCREMENT` | `IDENTITY(1,1)` | `SEQUENCE` | `AUTOINCREMENT` |
| String concat | `\|\|` or `CONCAT()` | `CONCAT()` | `+` or `CONCAT()` | `\|\|` | `\|\|` |
| Limit rows | `LIMIT n OFFSET m` | `LIMIT n OFFSET m` | `TOP n` / `OFFSET FETCH` | `ROWNUM` / `FETCH FIRST` | `LIMIT n` |
| Current datetime | `NOW()` / `CURRENT_TIMESTAMP` | `NOW()` | `GETDATE()` | `SYSDATE` | `datetime('now')` |
| String to date | `TO_DATE('2024-01-01', 'YYYY-MM-DD')` | `STR_TO_DATE(...)` | `CONVERT(DATE, ...)` | `TO_DATE(...)` | `date(...)` |
| Case-insensitive LIKE | `ILIKE` | `LIKE` (default) | `LIKE` (default) | `UPPER() LIKE` | `LIKE` (default) |
| Upsert | `ON CONFLICT DO UPDATE` | `ON DUPLICATE KEY UPDATE` | `MERGE` | `MERGE` | `ON CONFLICT` |
| Full-text search | `tsvector` + `@@` | `MATCH ... AGAINST` | `CONTAINS` | `CONTAINS` | `FTS5` |
| Regex | `~`, `~*`, `!~` | `REGEXP` | `LIKE` only (no native) | `REGEXP_LIKE` | `REGEXP` |
| Recursive CTE | `WITH RECURSIVE` | `WITH RECURSIVE` (8.0+) | `WITH` (implicit) | `WITH` (implicit) | `WITH RECURSIVE` |
| JSON support | `JSON`, `JSONB` (best) | `JSON` | `JSON` (2016+) | `JSON` (12c+) | Limited |
| Materialized Views | Yes | No (workaround needed) | Yes (Indexed Views) | Yes | No |
| Window Functions | Full support | 8.0+ | Full support | Full support | 3.25+ |

### Most Common Mistakes Cheatsheet

| Mistake | Why It's Wrong | Fix |
|---|---|---|
| `WHERE col = NULL` | NULL comparisons are always NULL | `WHERE col IS NULL` |
| `SELECT *` in production | Slow, fragile, wasteful | Select only needed columns |
| Missing index on FK | Slow JOINs and CASCADE operations | Always index FK columns |
| `NOT IN` with NULL in list | Returns zero rows | Use `NOT EXISTS` |
| No WHERE on UPDATE/DELETE | Affects all rows | Always use WHERE |
| Aggregate alias in HAVING | Alias not available | Repeat the expression |
| LIKE '%term' | Can't use index | Use full-text search |
| String in numeric column | Implicit cast, no index | Match column data types |
| Storing comma-separated IDs | Violates 1NF, hard to query | Use junction table |
| Ignoring EXPLAIN | Flying blind on performance | EXPLAIN before optimizing |

---

*End of The SQL Bible — Happy Querying! 🚀*