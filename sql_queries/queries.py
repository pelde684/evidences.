import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()


def show(title, query):
    """Run a SELECT and print the result as a neat table."""
    cur.execute(query)
    headers = [d[0] for d in cur.description]
    rows = cur.fetchall()
    widths = [max(len(str(x)) for x in [h] + [r[i] for r in rows])
              for i, h in enumerate(headers)]
    print("\n" + title)
    print(" | ".join(h.ljust(w) for h, w in zip(headers, widths)))
    print("-+-".join("-" * w for w in widths))
    for r in rows:
        print(" | ".join(str(v).ljust(w) for v, w in zip(r, widths)))


# ---------- Create sample tables ----------
cur.execute("""
CREATE TABLE Department (
    DeptID INTEGER PRIMARY KEY,
    DeptName TEXT)
""")
cur.execute("""
CREATE TABLE Student (
    StudentID INTEGER PRIMARY KEY,
    Name TEXT,
    DeptID INTEGER,
    Marks INTEGER,
    Year INTEGER,
    FOREIGN KEY (DeptID) REFERENCES Department(DeptID))
""")

cur.executemany("INSERT INTO Department VALUES (?,?)", [
    (1, "Software Engineering"),
    (2, "Civil Engineering"),
    (3, "Electrical Engineering"),
    (4, "Architecture"),
])
cur.executemany("INSERT INTO Student VALUES (?,?,?,?,?)", [
    (1, "Pema", 1, 82, 2),
    (2, "Tashi", 1, 67, 2),
    (3, "Choden", 2, 74, 1),
    (4, "Dorji", 3, 58, 3),
    (5, "Sonam", 1, 91, 3),
    (6, "Karma", 2, 63, 1),
    (7, "Yangchen", 3, 79, 2),
    (8, "Ugyen", 1, 45, 1),
])

# ---------- SELECT ----------
show("QUERY 1: SELECT all columns", "SELECT * FROM Student")

show("QUERY 2: SELECT chosen columns", "SELECT Name, Marks FROM Student")

# ---------- WHERE ----------
show("QUERY 3: WHERE Marks are 70 or more", """
SELECT Name, Marks FROM Student
WHERE Marks >= 70""")

show("QUERY 4: WHERE with AND (Software Engineering, Marks 60 or more)", """
SELECT Name, Marks FROM Student
WHERE DeptID = 1 AND Marks >= 60""")

show("QUERY 5: WHERE with LIKE (names starting with T)", """
SELECT Name, Marks FROM Student
WHERE Name LIKE 'T%'""")

# ---------- ORDER BY ----------
show("QUERY 6: ORDER BY Marks, highest first", """
SELECT Name, Marks FROM Student
ORDER BY Marks DESC""")

show("QUERY 7: ORDER BY two columns (Year, then Name)", """
SELECT Name, Year FROM Student
ORDER BY Year ASC, Name ASC""")

show("QUERY 8: Top 3 students by Marks (ORDER BY with LIMIT)", """
SELECT Name, Marks FROM Student
ORDER BY Marks DESC
LIMIT 3""")

# ---------- JOIN ----------
show("QUERY 9: INNER JOIN (student with department name)", """
SELECT s.Name, d.DeptName, s.Marks
FROM Student s
JOIN Department d ON s.DeptID = d.DeptID""")

show("QUERY 10: JOIN + WHERE + ORDER BY (Software Engineering, best first)", """
SELECT s.Name, s.Marks
FROM Student s
JOIN Department d ON s.DeptID = d.DeptID
WHERE d.DeptName = 'Software Engineering'
ORDER BY s.Marks DESC""")

show("QUERY 11: LEFT JOIN (departments with no students)", """
SELECT d.DeptName
FROM Department d
LEFT JOIN Student s ON d.DeptID = s.DeptID
WHERE s.StudentID IS NULL""")