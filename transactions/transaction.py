import sqlite3
import os

DB = "bank.db"
if os.path.exists(DB):
    os.remove(DB)

conn = sqlite3.connect(DB)
cur = conn.cursor()


def show(connection, title):
    """Print the current balances as a neat table."""
    rows = connection.execute(
        "SELECT AccountID, Owner, Balance FROM Account ORDER BY AccountID"
    ).fetchall()
    print("\n" + title)
    print("AccountID | Owner | Balance")
    print("----------+-------+--------")
    for r in rows:
        print(f"{r[0]:<9} | {r[1]:<5} | {r[2]}")


# ---------- Setup ----------
cur.execute("""
CREATE TABLE Account (
    AccountID INTEGER PRIMARY KEY,
    Owner TEXT,
    Balance INTEGER CHECK (Balance >= 0))
""")
cur.executemany("INSERT INTO Account VALUES (?,?,?)",
                [(1, "Pema", 1000), (2, "Tashi", 500)])
conn.commit()
show(conn, "START: opening balances")

# ---------- TEST 1: COMMIT ----------
cur.execute("UPDATE Account SET Balance = Balance - 200 WHERE AccountID = 1")
cur.execute("UPDATE Account SET Balance = Balance + 200 WHERE AccountID = 2")
conn.commit()
show(conn, "TEST 1: transfer 200 from Pema to Tashi, then COMMIT")

# ---------- TEST 2: ROLLBACK ----------
cur.execute("UPDATE Account SET Balance = Balance - 300 WHERE AccountID = 1")
show(conn, "TEST 2a: after the debit, BEFORE rollback (change not saved yet)")
conn.rollback()
show(conn, "TEST 2b: after ROLLBACK (back to the last committed values)")

# ---------- TEST 3: ATOMICITY + CONSISTENCY ----------
print("\nTEST 3: transfer 900 from Pema (has only 800)")
try:
    cur.execute("UPDATE Account SET Balance = Balance + 900 WHERE AccountID = 2")
    show(conn, "TEST 3a: Tashi credited, Pema not debited yet")
    cur.execute("UPDATE Account SET Balance = Balance - 900 WHERE AccountID = 1")
    conn.commit()
except sqlite3.IntegrityError as e:
    print("Error ->", e)
    conn.rollback()
    print("Transaction rolled back")
show(conn, "TEST 3b: after the failed transfer, the credit was undone too")

# ---------- TEST 4: ISOLATION ----------
conn2 = sqlite3.connect(DB)
cur.execute("UPDATE Account SET Balance = Balance - 100 WHERE AccountID = 1")
show(conn, "TEST 4a: connection 1 sees its own uncommitted change")
show(conn2, "TEST 4b: connection 2 still sees the OLD balance")
conn.commit()
show(conn2, "TEST 4c: after connection 1 COMMITs, connection 2 sees the new balance")
conn2.close()

# ---------- TEST 5: DURABILITY ----------
conn.close()
conn3 = sqlite3.connect(DB)
show(conn3, "TEST 5: closed and reopened the database, committed data is still there")
conn3.close()