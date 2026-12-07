import csv

data = [
    {"Name": "Lakshmi", "Age": 20, "Mark": 90},
    {"Name": "Nandana", "Age": 23, "Mark": 85},
    {"Name": "Anupriya", "Age": 21, "Mark": 95}
]

with open("student.csv", "w", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=["Name", "Age", "Mark"]
    )

    writer.writeheader()
    writer.writerows(data)

print("CSV file created successfully")

with open("student.csv", "r") as f:
    reader = csv.reader(f)

    for row in reader:
        print(row)
