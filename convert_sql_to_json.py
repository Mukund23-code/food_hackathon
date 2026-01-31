import re
import json

# Open the SQL file
with open("restaurants.sql", "r") as f:
    lines = f.readlines()

data = []

# Process each INSERT line
for line in lines:
    if line.strip().startswith("INSERT INTO restaurants"):
        # Extract values inside parentheses
        values = re.findall(r'\((.*?)\)', line)[0]
        parts = [v.strip().strip("'") for v in values.split(",")]
        # Convert to appropriate types
        record = {
            "restaurant_id": int(parts[0]),
            "restaurant_name": parts[1],
            "cuisine": parts[2],
            "rating": float(parts[3])
        }
        data.append(record)

# Write to JSON file
with open("restaurants.json", "w") as f:
    json.dump(data, f, indent=2)

print("restaurants.json created successfully!")