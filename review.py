import csv

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

status = {e["employee_id"]: e["status"] for e in read("employees.csv")}

for account in read("accounts.csv"):
    left = status.get(account["employee_id"]) == "terminated"
    if left and account["enabled"] == "yes":
        print(f"HIGH: disable {account['username']} (owner has left)")
    if account["employee_id"] not in status and account["enabled"] == "yes":
        print(f"HIGH: review {account['username']} (no matching employee)")
role = {e["employee_id"]: e["role"] for e in read("employees.csv")}
owner = {a["username"]: a["employee_id"] for a in read("accounts.csv")}
allowed = {(r["role"], r["permission"]) for r in read("roles.csv")}

for row in read ("permissions.csv"):
    job = role.get(owner.get(row["username"]))
    if (job, row["permission"]) not in allowed:
        print(f"MEDIUM: remove {row['permission']} from {row['username']}")