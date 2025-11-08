import csv
import json

# Change this to your CSV file name
input_file = "yourfile.csv.csv"
output_file = "output.json"

with open(input_file, "r", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    data = list(reader)

with open(output_file, "w", encoding="utf-8") as json_file:
    json.dump(data, json_file, indent=4, ensure_ascii=False)

print("✅ Converted:", input_file, "→", output_file)
