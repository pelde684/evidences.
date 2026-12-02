# SQL Query Practice: SELECT, WHERE, ORDER BY and JOIN

## Aim
To practise retrieving data with SQL by writing queries that use `SELECT`, `WHERE`, `ORDER BY` and `JOIN` on sample tables.

## Tools
- Python 3 with the built-in `sqlite3` module
- VS Code
- File: `queries.py`

## Sample tables

**Department**

| DeptID (PK) | DeptName |
|---|---|
| 1 | Software Engineering |
| 2 | Civil Engineering |
| 3 | Electrical Engineering |
| 4 | Architecture |

**Student** (DeptID is a foreign key to Department)

| StudentID (PK) | Name | DeptID (FK) | Marks | Year |
|---|---|---|---|---|
| 1 | Pema | 1 | 82 | 2 |
| 2 | Tashi | 1 | 67 | 2 |
| 3 | Choden | 2 | 74 | 1 |
| 4 | Dorji | 3 | 58 | 3 |
| 5 | Sonam | 1 | 91 | 3 |
| 6 | Karma | 2 | 63 | 1 |
| 7 | Yangchen | 3 | 79 | 2 |
| 8 | Ugyen | 1 | 45 | 1 |

## Queries and expected results

| # | Concept | Query | Expected result |
|---|---|---|---|
| 1 | SELECT all columns | `SELECT * FROM Student` | All 8 students |
| 2 | SELECT chosen columns | `SELECT Name, Marks FROM Student` | Name and Marks of all 8 students |
| 3 | WHERE comparison | `WHERE Marks >= 70` | Pema 82, Choden 74, Sonam 91, Yangchen 79 |
| 4 | WHERE with AND | `WHERE DeptID = 1 AND Marks >= 60` | Pema 82, Tashi 67, Sonam 91 |
| 5 | WHERE with LIKE | `WHERE Name LIKE 'T%'` | Tashi 67 |
| 6 | ORDER BY descending | `ORDER BY Marks DESC` | Sonam 91 first, Ugyen 45 last |
| 7 | ORDER BY two columns | `ORDER BY Year ASC, Name ASC` | Year 1: Choden, Karma, Ugyen; Year 2: Pema, Tashi, Yangchen; Year 3: Dorji, Sonam |
| 8 | ORDER BY with LIMIT | `ORDER BY Marks DESC LIMIT 3` | Sonam 91, Pema 82, Yangchen 79 |
| 9 | INNER JOIN | `Student JOIN Department ON s.DeptID = d.DeptID` | Each student with their department name |
| 10 | JOIN + WHERE + ORDER BY | Software Engineering students, best first | Sonam 91, Pema 82, Tashi 67, Ugyen 45 |
| 11 | LEFT JOIN | Departments with no students | Architecture |

## Key points learned
- `SELECT` chooses which columns to show, and `WHERE` chooses which rows.
- `ORDER BY` sorts the result, and `LIMIT` keeps only the top rows.
- `INNER JOIN` shows only rows that match in both tables.
- `LEFT JOIN` keeps every row from the left table, even with no match, so it can find a department with no students.

## Testing and validation
I compared the output of each query with the result I expected from the sample data. All results matched.

## Screenshots
(insert your screenshots here)

## Reflection
(write 3 to 4 sentences in your own words about what was difficult and how you fixed it)