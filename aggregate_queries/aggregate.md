# Aggregate Query Practice: GROUP BY, HAVING, COUNT, SUM, AVG

## Aim
To practise queries that summarise data using aggregate functions, `GROUP BY` and `HAVING`.

## Tools
- Python 3 with the built-in `sqlite3` module
- VS Code
- File: `aggregate.py`

## Sample table: Sale
Amount of a sale = Quantity x Price.

| SaleID | Item | Category | Quantity | Price | Branch |
|---|---|---|---|---|---|
| 1 | Pen | Stationery | 10 | 5 | Thimphu |
| 2 | Notebook | Stationery | 5 | 40 | Thimphu |
| 3 | Rice | Grocery | 20 | 60 | Paro |
| 4 | Tea | Grocery | 8 | 120 | Thimphu |
| 5 | Pen | Stationery | 15 | 5 | Paro |
| 6 | Oil | Grocery | 6 | 150 | Paro |
| 7 | Notebook | Stationery | 12 | 40 | Paro |
| 8 | Tea | Grocery | 4 | 120 | Paro |

## Queries and expected results

| # | Concept | Expected result |
|---|---|---|
| 1 | COUNT of all sales | 8 |
| 2 | SUM, AVG, MIN, MAX of amount | 4345, 543.13, 50, 1200 |
| 3 | GROUP BY Category | Grocery 4 sales, 3540; Stationery 4 sales, 805 |
| 4 | GROUP BY Branch | Paro 5 sales, 3135; Thimphu 3 sales, 1210 |
| 5 | AVG, MIN, MAX per Category | Grocery 885.0, 480, 1200; Stationery 201.25, 50, 480 |
| 6 | GROUP BY Item (quantity) | Notebook 17, Oil 6, Pen 25, Rice 20, Tea 12 |
| 7 | GROUP BY Branch and Category | Four groups (Paro and Thimphu, each with Grocery and Stationery) |
| 8 | WHERE before GROUP BY | Paro only: Grocery 2580, Stationery 555 |
| 9 | HAVING SUM > 1000 | Tea 1440, Rice 1200 |
| 10 | HAVING COUNT >= 2 | Notebook, Pen, Tea |

## Key points learned
- Aggregate functions (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) turn many rows into one value.
- `GROUP BY` makes one result row for each group.
- Every column in `SELECT` that is not aggregated must be in `GROUP BY`.
- `WHERE` filters rows before grouping, and `HAVING` filters groups after grouping.

## Testing and validation
I added up the group totals by hand to check them against the overall total of 4345. Both the Category totals (3540 + 805) and the Branch totals (3135 + 1210) matched.

## Screenshots
(insert your screenshots here)

## Reflection
(write 3 to 4 sentences in your own words about what was difficult, for example the difference between WHERE and HAVING)