import csv

with open("sample_data/api_logs_trimmed.csv", "r") as f:
    reader= csv.DictReader(f)
    for row in reader:
        if row["status_code"] != "200":
            print (row)
