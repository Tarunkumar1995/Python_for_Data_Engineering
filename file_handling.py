import pandas as pd

# # Large CSV → process in chunks & calculate total revenue
# chunk_size =50000
# tot_revenue =0
# for chunk in open("transactions.csv", chunk_size = chunk_size):
#     tot_revenue += chunk["amount"].sum()
#
# print(tot_revenue)
#
# # Validate CSV header
#
# expected = ["id", "name", "amount", "date"]
#
# df= pd.read_csv("file.csv", nrows= 1)
# actual = list(df.columns)
#
# if actual != expected:
#     raise ValueError("Schema mismatch")


# Extract product names from JSON
data = {
    "order_id": 101,
    "items": [
        {"name": "Laptop", "price": 1200},
        {"name": "Mouse", "price": 30},
        {"name": "Keyboard", "price": 75}
    ]
}

product_names = [item["name"] for item in data["items"]]
print(product_names)

# find the names of products that cost more than $100.
data = {
    "order_id": 101,
    "items": [
        {"name": "Laptop", "price": 1200, "qty": 1},
        {"name": "Mouse", "price": 30, "qty": 2},
        {"name": "Monitor", "price": 300, "qty": 1},
        {"name": "Webcam", "price": 50, "qty": 1}
    ]
}

filter_products = [item["name"] for item in data["items"] if item["price"] > 100]
print("Products costs more than 100$  ", filter_products)

# Merge two JSON datasets by customer_id

data1 = [
    {"customer_id": 101, "name": "Alice", "city": "New York"},
    {"customer_id": 102, "name": "Bob", "city": "London"},
    {"customer_id": 103, "name": "Carol", "city": "Paris"}
]

data2 = [
    {"customer_id": 102, "last_login": "2024-11-01", "status": "Active"},
    {"customer_id": 101, "last_login": "2024-12-10", "status": "Active"},
    {"customer_id": 103, "last_login": "2024-09-05", "status": "Inactive"},
    {"customer_id": 104, "last_login": "2024-11-20", "status": "Active"} # New ID, not in data1
]

result = {}

for record in data1:
    customer_id = record["customer_id"]
    result[customer_id] = record

for record in data2:
    customer_id = record["customer_id"]
    if customer_id not in result:
        result[customer_id] = record
    else:
        result[customer_id].update(record)

print(result)

# Calculate total order price
import pandas as pd

data = [
    {
        "order_id": 99,
        "items": [
            {"item": "Laptop", "price": 1200, "qty": 1},
            {"item": "Mouse", "price": 30, "qty": 2} # Total price: 30 * 2 = 60
        ]
    },
    {
        "order_id": 100,
        "items": [
            {"item": "Monitor", "price": 300, "qty": 1},
            {"item": "Keyboard", "price": 75, "qty": 1}
        ]
    }
]

df = pd.DataFrame(data)
print("--- Original DataFrame ---")
print(df)


df["tot_price"] = df["items"].apply(
    lambda itemlist : sum(item["price"]* item["qty"] for item in itemlist)
)

print(df)

# Validate age and salary range
data = {
    "name": ["A", "B", "C", "D"],
    "age": [30, 70, 45, 22],
    "salary": [50000, 80000, -10, 60000]
}

df= pd.DataFrame(data)
print(df)

age_validation = df["age"].between(18,65)
salary_validation = df["salary"]> 0

all_validations = age_validation & salary_validation

if not all_validations.all():
    invalid_data = df[~all_validations]
    raise ValueError(f"Data Validation failed {len(invalid_data)} row(s) detected")
else:
    print("All age and salary data passed validation.")