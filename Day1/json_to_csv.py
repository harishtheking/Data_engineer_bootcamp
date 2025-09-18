#!/usr/bin/env python3
import json
import csv

# Step 1: Load JSON
with open("sample.json", "r") as f:
    data = json.load(f)

# Step 2: Define CSV file
with open("output.csv", "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=["id", "name", "age", "city", "skills"])
    writer.writeheader()

    for record in data:
        writer.writerow({
            "id": record["id"],
            "name": record["name"],
            "age": record["age"],
            "city": record["city"],
            "skills": ",".join(record["skills"])  # join list into string
        })

print("✅ JSON successfully converted to output.csv")

