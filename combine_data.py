import pandas as pd
import sqlite3
import json

# 1️⃣ Load Orders CSV
orders = pd.read_csv("orders.csv")

# 2️⃣ Load Users (CSV or JSON)
try:
    users = pd.read_csv("users.csv")
except:
    with open("users.json", "r") as f:
        users = pd.DataFrame(json.load(f))

# 3️⃣ Load Restaurants from SQL
conn = sqlite3.connect(":memory:")
with open("restaurants.sql", "r") as f:
    conn.executescript(f.read())

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# 4️⃣ Merge datasets
merged_df = orders.merge(users, on="user_id", how="left")
merged_df = merged_df.merge(restaurants, on="restaurant_id", how="left")

# 5️⃣ Save final dataset
merged_df.to_csv("final_food_delivery_dataset.csv", index=False)

print("✅ Final dataset created: final_food_delivery_dataset.csv")