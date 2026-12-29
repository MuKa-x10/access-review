# Access review

Python script that flags accounts still enabled after their owner has left. A hands-on IAM project using sample data.

## Files
- `employees.csv`: sample HR list with each employee's status
- `accounts.csv`: sample user accounts linked by employee ID
- `review.py`: flags accounts still enabled for terminated employees

## Run it
    python3 review.py

## Why it matters
Leftover accounts can let former employees, or attackers, get in.

All data is made up.

## Next
- Orphaned accounts
- Role-based permission checks
- Separation of duties
