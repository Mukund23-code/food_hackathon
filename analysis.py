import pandas as pd

# Load final dataset
df = pd.read_csv("final_food_delivery_dataset.csv")

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True)

print("Q1: Total orders placed by Gold members")
q1 = len(df[df["membership"] == "Gold"])
print(q1)
print("-" * 50)

print("Q2: Total revenue from Hyderabad (rounded)")
q2 = round(df[df["city"] == "Hyderabad"]["total_amount"].sum())
print(q2)
print("-" * 50)

print("Q3: Distinct users who placed at least one order")
q3 = df["user_id"].nunique()
print(q3)
print("-" * 50)

print("Q4: Average order value for Gold members (rounded to 2 decimals)")
q4 = round(df[df["membership"] == "Gold"]["total_amount"].mean(), 2)
print(q4)
print("-" * 50)

print("Q5: Orders placed for restaurants with rating >= 4.5")
q5 = len(df[df["rating"] >= 4.5])
print(q5)
print("-" * 50)

print("Q6: Orders placed in top revenue city among Gold members only")

gold_city_revenue = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

top_city = gold_city_revenue.index[0]

q6 = len(
    df[
        (df["membership"] == "Gold") &
        (df["city"] == top_city)
    ]
)

print("Top Gold revenue city:", top_city)
print("Orders in that city:", q6)
print("-" * 50)