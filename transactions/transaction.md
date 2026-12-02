# Transaction Exercise: ACID, COMMIT and ROLLBACK

## Aim
To understand how transactions keep a database reliable, using a bank transfer example with `COMMIT` and `ROLLBACK`, and to show the four ACID properties.

## Tools
- Python 3 with the built-in `sqlite3` module
- VS Code
- File: `transaction.py`

## Sample table: Account
The rule `CHECK (Balance >= 0)` stops a balance from going below zero.

| AccountID | Owner | Balance |
|---|---|---|
| 1 | Pema | 1000 |
| 2 | Tashi | 500 |

## ACID properties

| Property | Meaning | Test |
|---|---|---|
| Atomicity | A transaction completes fully or not at all | Test 3 |
| Consistency | The database moves from one valid state to another | Test 3 |
| Isolation | Concurrent transactions do not see each other's unfinished changes | Test 4 |
| Durability | Committed data is not lost, even after closing the database | Test 5 |

## Tests and results

| Test | Action | Result |
|---|---|---|
| 1 | Transfer 200 from Pema to Tashi, then COMMIT | Pema 800, Tashi 700 (saved) |
| 2 | Debit 300 from Pema, then ROLLBACK | Pema back to 800 |
| 3 | Transfer 900 from Pema, who has only 800 | Error: CHECK constraint failed; ROLLBACK undid Tashi's credit, so Tashi stayed at 700 |
| 4 | Change a balance on connection 1 without COMMIT | Connection 2 still saw the old value until COMMIT |
| 5 | Close and reopen the database | Committed balances were still there |

## Key points learned
- `COMMIT` saves all changes in a transaction permanently.
- `ROLLBACK` cancels all changes made since the last `COMMIT`.
- A transfer needs two updates, so they must succeed or fail together (atomicity).
- A rule such as `CHECK (Balance >= 0)` protects consistency.
- Uncommitted changes are hidden from other connections (isolation).

## Testing and validation
I compared the output of each test with the result I expected. All results matched.

## Screenshots
(insert your screenshots here)

## Reflection
(write 3 to 4 sentences in your own words about what was difficult, for example why the credit to Tashi had to be undone in Test 3)