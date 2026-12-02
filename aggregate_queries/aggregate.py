import sqlite3

conn = sqlite3.connect(":memory:")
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


# ---------- Create sample table ----------
cur.execute("""
CREATE TABLE Sale (
    SaleID INTEGER PRIMARY KEY,
    Item TEXT,
    Category TEXT,
    Quantity INTEGER,
    Price INTEGER,
    Branch TEXT)
""")
cur.executemany("INSERT INTO Sale VALUES (?,?,?,?,?,?)", [
    (1, "Pen",      "Stationery", 10,   5, "Thimphu"),
    (2, "Notebook", "Stationery",  5,  40, "Thimphu"),
    (3, "Rice",     "Grocery",    20,  60, "Paro"),
    (4, "Tea",      "Grocery",     8, 120, "Thimphu"),
    (5, "Pen",      "Stationery", 15,   5, "Paro"),
    (6, "Oil",      "Grocery",     6, 150, "Paro"),
    (7, "Notebook", "Stationery", 12,  40, "Paro"),
    (8, "Tea",      "Grocery",     4, 120, "Paro"),
])

show("TABLE: Sale", "SELECT * FROM Sale")

# ---------- Aggregate functions on the whole table ----------
show("QUERY 1: COUNT (number of sales)",
     "SELECT COUNT(*) AS TotalSales FROM Sale")

show("QUERY 2: SUM, AVG, MIN, MAX of sale amount (Quantity x Price)", """
SELECT SUM(Quantity * Price)           AS TotalRevenue,
       ROUND(AVG(Quantity * Price), 2) AS AverageSale,
       MIN(Quantity * Price)           AS SmallestSale,
       MAX(Quantity * Price)           AS LargestSale
FROM Sale""")

# ---------- GROUP BY ----------
show("QUERY 3: GROUP BY Category (count and revenue)", """
SELECT Category,
       COUNT(*)              AS Sales,
       SUM(Quantity * Price) AS Revenue
FROM Sale
GROUP BY Category""")

show("QUERY 4: GROUP BY Branch (count and revenue)", """
SELECT Branch,
       COUNT(*)              AS Sales,
       SUM(Quantity * Price) AS Revenue
FROM Sale
GROUP BY Branch""")

show("QUERY 5: AVG, MIN and MAX per Category", """
SELECT Category,
       ROUND(AVG(Quantity * Price), 2) AS AverageSale,
       MIN(Quantity * Price)           AS Smallest,
       MAX(Quantity * Price)           AS Largest
FROM Sale
GROUP BY Category""")

show("QUERY 6: GROUP BY Item with total quantity sold", """
SELECT Item,
       COUNT(*)      AS Sales,
       SUM(Quantity) AS TotalQuantity
FROM Sale
GROUP BY Item
ORDER BY Item""")

show("QUERY 7: GROUP BY two columns (Branch and Category)", """
SELECT Branch, Category,
       COUNT(*)              AS Sales,
       SUM(Quantity * Price) AS Revenue
FROM Sale
GROUP BY Branch, Category
ORDER BY Branch, Category""")

# ---------- WHERE vs HAVING ----------
show("QUERY 8: WHERE filters rows BEFORE grouping (Paro only)", """
SELECT Category, SUM(Quantity * Price) AS Revenue
FROM Sale
WHERE Branch = 'Paro'
GROUP BY Category""")

show("QUERY 9: HAVING filters groups AFTER grouping (revenue over 1000)", """
SELECT Item, SUM(Quantity * Price) AS Revenue
FROM Sale
GROUP BY Item
HAVING SUM(Quantity * Price) > 1000
ORDER BY Revenue DESC""")

show("QUERY 10: HAVING with COUNT (items sold more than once)", """
SELECT Item, COUNT(*) AS Sales
FROM Sale
GROUP BY Item
HAVING COUNT(*) >= 2
ORDER BY Item""")