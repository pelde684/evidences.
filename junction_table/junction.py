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


# ---------- Create tables ----------
cur.execute("""
CREATE TABLE Member (
    MemberID INTEGER PRIMARY KEY,
    Name TEXT)
""")
cur.execute("""
CREATE TABLE Book (
    BookID INTEGER PRIMARY KEY,
    Title TEXT)
""")
cur.execute("""
CREATE TABLE Borrowing (
    MemberID INTEGER,
    BookID INTEGER,
    BorrowDate TEXT,
    ReturnDate TEXT,
    PRIMARY KEY (MemberID, BookID, BorrowDate),
    FOREIGN KEY (MemberID) REFERENCES Member(MemberID),
    FOREIGN KEY (BookID) REFERENCES Book(BookID))
""")

# ---------- Insert sample data ----------
cur.executemany("INSERT INTO Member VALUES (?,?)",
                [(1, "Pema"), (2, "Tashi"), (3, "Choden")])
cur.executemany("INSERT INTO Book VALUES (?,?)",
                [(101, "Databases"), (102, "Networking"), (103, "Linux Basics")])
cur.executemany("INSERT INTO Borrowing VALUES (?,?,?,?)", [
    (1, 101, "2026-09-01", "2026-09-10"),
    (1, 102, "2026-09-03", None),
    (2, 101, "2026-09-12", None),
    (3, 103, "2026-09-06", None),
])

show("TABLE: Member", "SELECT * FROM Member")
show("TABLE: Book", "SELECT * FROM Book")
show("TABLE: Borrowing (junction table, None = not returned yet)",
     "SELECT * FROM Borrowing")

# ---------- Queries across the relationship ----------
show("QUERY 1: Who borrowed which book", """
SELECT m.Name, b.Title, br.BorrowDate
FROM Member m
JOIN Borrowing br ON m.MemberID = br.MemberID
JOIN Book b ON br.BookID = b.BookID
ORDER BY m.Name""")

show("QUERY 2: Number of books borrowed by each member", """
SELECT m.Name, COUNT(*) AS BooksBorrowed
FROM Member m
JOIN Borrowing br ON m.MemberID = br.MemberID
GROUP BY m.Name""")

show("QUERY 3: Number of members who borrowed each book", """
SELECT b.Title, COUNT(*) AS TimesBorrowed
FROM Book b
JOIN Borrowing br ON b.BookID = br.BookID
GROUP BY b.Title""")

# ---------- Testing the keys ----------
try:
    cur.execute("INSERT INTO Borrowing VALUES (1, 101, '2026-09-01', NULL)")
except sqlite3.IntegrityError as e:
    print("\nTEST 1: duplicate borrowing rejected (primary key) ->", e)

try:
    cur.execute("INSERT INTO Borrowing VALUES (9, 101, '2026-09-20', NULL)")
except sqlite3.IntegrityError as e:
    print("TEST 2: unknown member rejected (foreign key) ->", e)

try:
    cur.execute("INSERT INTO Borrowing VALUES (1, 999, '2026-09-20', NULL)")
except sqlite3.IntegrityError as e:
    print("TEST 3: unknown book rejected (foreign key) ->", e)

cur.execute("INSERT INTO Borrowing VALUES (1, 101, '2026-09-20', NULL)")
print("TEST 4: same member borrowing the same book on a new date is allowed")