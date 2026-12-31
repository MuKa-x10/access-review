# Access review

Python script that flags risky user accounts. A hands-on IAM project using sample data.

## What it checks
- **Departed employees:** accounts still enabled after the owner has left
- **Orphaned accounts:** enabled accounts that match no employee
- **Excess permissions:** access that the owner's role doesn't allow (least privilege)
- **Seperation of duties:** one user who can both create and approve payments

## Files
- `employees.csv`: employees, their status and role
- `accounts.csv`: user accounts linked by employee ID
- `roles.csv`: permissions each role is allowed
- `permissions.csv`: permissions each account has
- `review.py`: runs all four checks

## Run it
    python3 review.py
    python3 test_review.py

## Example output
    HIGH: disable blake (owner has left)
    HIGH: review temp1 (no matching employee)
    MEDIUM: remove edit_servers from avery
    HIGH: avery can both create and approve payments

## Why it matters
Extra or leftover access gives attackers, or former staff, more ways to do damage.

All data is made up.
