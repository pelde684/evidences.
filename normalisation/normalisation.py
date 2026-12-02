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


# ---------- STEP 0: Unnormalised table (UNF) ----------
cur.execute("""
CREATE TABLE Enrollment_UNF (
    StudentID INTEGER, StudentName TEXT, Courses TEXT,
    Instructor TEXT, Office TEXT)
""")
cur.executemany("INSERT INTO Enrollment_UNF VALUES (?,?,?,?,?)", [
    (1, "Pema", "101 Databases, 102 Networking", "Dorji, Choden", "A1, B2"),
    (2, "Tashi", "101 Databases", "Dorji", "A1"),
])
show("STEP 0: Unnormalised table (cells hold many values)",
     "SELECT * FROM Enrollment_UNF")

# ---------- STEP 1: First Normal Form ----------
cur.execute("""
CREATE TABLE Enrollment_1NF (
    StudentID INTEGER, StudentName TEXT, CourseID INTEGER,
    CourseTitle TEXT, Instructor TEXT, Office TEXT,
    PRIMARY KEY (StudentID, CourseID))
""")
cur.executemany("INSERT INTO Enrollment_1NF VALUES (?,?,?,?,?,?)", [
    (1, "Pema", 101, "Databases", "Dorji", "A1"),
    (1, "Pema", 102, "Networking", "Choden", "B2"),
    (2, "Tashi", 101, "Databases", "Dorji", "A1"),
])
show("STEP 1: 1NF (one value per cell, key = StudentID + CourseID)",
     "SELECT * FROM Enrollment_1NF")

# ---------- STEP 2: Second Normal Form ----------
cur.execute("CREATE TABLE Student_2NF (StudentID INTEGER PRIMARY KEY, StudentName TEXT)")
cur.execute("""CREATE TABLE Course_2NF (
    CourseID INTEGER PRIMARY KEY, CourseTitle TEXT, Instructor TEXT, Office TEXT)""")
cur.execute("""CREATE TABLE Enrollment_2NF (
    StudentID INTEGER, CourseID INTEGER,
    PRIMARY KEY (StudentID, CourseID),
    FOREIGN KEY (StudentID) REFERENCES Student_2NF(StudentID),
    FOREIGN KEY (CourseID) REFERENCES Course_2NF(CourseID))""")
cur.executemany("INSERT INTO Student_2NF VALUES (?,?)", [(1, "Pema"), (2, "Tashi")])
cur.executemany("INSERT INTO Course_2NF VALUES (?,?,?,?)", [
    (101, "Databases", "Dorji", "A1"), (102, "Networking", "Choden", "B2")])
cur.executemany("INSERT INTO Enrollment_2NF VALUES (?,?)", [(1, 101), (1, 102), (2, 101)])
show("STEP 2: Student_2NF (partial dependency removed)", "SELECT * FROM Student_2NF")
show("STEP 2: Course_2NF (Office still depends on Instructor)", "SELECT * FROM Course_2NF")
show("STEP 2: Enrollment_2NF", "SELECT * FROM Enrollment_2NF")

# ---------- STEP 3: Third Normal Form ----------
cur.execute("CREATE TABLE Student (StudentID INTEGER PRIMARY KEY, StudentName TEXT)")
cur.execute("""CREATE TABLE Instructor (
    InstructorID INTEGER PRIMARY KEY, InstructorName TEXT, Office TEXT)""")
cur.execute("""CREATE TABLE Course (
    CourseID INTEGER PRIMARY KEY, CourseTitle TEXT, InstructorID INTEGER,
    FOREIGN KEY (InstructorID) REFERENCES Instructor(InstructorID))""")
cur.execute("""CREATE TABLE Enrollment (
    StudentID INTEGER, CourseID INTEGER,
    PRIMARY KEY (StudentID, CourseID),
    FOREIGN KEY (StudentID) REFERENCES Student(StudentID),
    FOREIGN KEY (CourseID) REFERENCES Course(CourseID))""")
cur.executemany("INSERT INTO Student VALUES (?,?)", [(1, "Pema"), (2, "Tashi")])
cur.executemany("INSERT INTO Instructor VALUES (?,?,?)", [(1, "Dorji", "A1"), (2, "Choden", "B2")])
cur.executemany("INSERT INTO Course VALUES (?,?,?)", [(101, "Databases", 1), (102, "Networking", 2)])
cur.executemany("INSERT INTO Enrollment VALUES (?,?)", [(1, 101), (1, 102), (2, 101)])
show("STEP 3: Instructor (transitive dependency removed)", "SELECT * FROM Instructor")
show("STEP 3: Course", "SELECT * FROM Course")

# ---------- VALIDATION ----------
show("CHECK 1: JOIN rebuilds the original data, nothing lost", """
SELECT s.StudentName, c.CourseTitle, i.InstructorName, i.Office
FROM Student s
JOIN Enrollment e ON s.StudentID = e.StudentID
JOIN Course c ON e.CourseID = c.CourseID
JOIN Instructor i ON c.InstructorID = i.InstructorID""")

# Duplicate enrolment must fail (composite primary key)
try:
    cur.execute("INSERT INTO Enrollment VALUES (1, 101)")
except sqlite3.IntegrityError as e:
    print("\nCHECK 2: duplicate enrolment rejected ->", e)

# Unknown student must fail (foreign key)
try:
    cur.execute("INSERT INTO Enrollment VALUES (9, 101)")
except sqlite3.IntegrityError as e:
    print("CHECK 3: unknown student rejected ->", e)

# Update anomaly test: change Dorji's office in ONE place
cur.execute("UPDATE Instructor SET Office = 'C3' WHERE InstructorID = 1")
show("CHECK 4: Dorji's office changed in one row only", """
SELECT c.CourseTitle, i.InstructorName, i.Office
FROM Course c JOIN Instructor i ON c.InstructorID = i.InstructorID""")