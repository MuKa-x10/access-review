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