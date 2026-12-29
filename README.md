# Access review

Python script that flags risky user accounts. A hands-on IAM project using sample data.

## What it checks
- **Departed employees:** accounts still enabled after the owner has left
- **Orphaned accounts:** enabled accounts that match no employee

## Files
- `employees.csv`: sample HR list with each employee's status
- `accounts.csv`: sample user accounts linked by employee ID
- `review.py`: runs both checks

## Run it
    python3 review.py

## Example output
    HIGH: disable blake (owner has left)
    HIGH: review temp1 (no matching employee)

## Why it matters
Accounts that should be gone, or that nobody owns, give attackers a way in that may go unnoticed.

All data is made up.

## Next
- Role-based permission checks
- Separation of duties