
import csv
from collections import Counter

def analyze_failed_logins(filename, threshold=5):
    failures = Counter()

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["status"].strip().lower() == "failed":
                failures[row["username"]] += 1

    print("\n--- Failed Login Report ---")

    for username, count in failures.most_common():
        if count >= threshold:
            print(f"ALERT: {username} - {count} failed logins")

if __name__ == "__main__":
    analyze_failed_logins("auth_logs.csv")
