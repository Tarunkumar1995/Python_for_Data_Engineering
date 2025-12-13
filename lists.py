# 1. Clean a list of file names

files = [" data.csv ", "", "USERS.JSON", "  logs.parquet  ", " "]

cleaned = [f.strip().lower() for f in files if f.strip()]
print(cleaned)

# 2. Filter only CSV files
files = ["user.csv", "data.json", "report.csv", "log.parquet"]

filter_files = [f for f in files if f.endswith(".csv")]
print(filter_files)

# 3. Flatten nested list of API pages

pages = [[{"id": 1}, {"id": 2}], [{"id": 3}], [{"id": 4}, {"id": 5}]]
page = [item for page in pages for item in page]
print(page)


# 4. Chunk list into batches of size 3

def chunk_lst(lst, size):
    return [lst[i:i + size] for i in range(0, len(lst), size)]


result = chunk_lst(list(range(10)), 3)
print(f"{result} chunk list batches")

# 5. Remove duplicate user IDs but preserve order
user_ids = [101, 102, 103, 101, 102, 104]
emp_lst = []
seen = set()

for i in user_ids:
    if i not in seen:
        seen.add(i)
        emp_lst.append(i)

print(emp_lst)

# 6. Convert list of strings to ints (skip errors)

values = ["1", "2", "abc", "5", "null", "9"]
empty_lst = []
for i in values:
    try:
        empty_lst.append(int(i))
    except:
        pass
print(empty_lst)

# 7. Sort (filename, size) by size DESC
files = [("a.csv", 220), ("b.csv", 50), ("c.csv", 900)]

sorted_files = sorted(files, key=lambda x: x[1], reverse=True)
print(sorted_files)

# 8. Extract domain names from email list
emails = ["a@gmail.com", "b@yahoo.com", "c@outlook.com"]
domain_names = [e.split("@")[1] for e in emails]
print(domain_names)

# 9. Split full names into first/last
names = ["Tom Hanks", "Al Pacino", "Brad Pitt"]
split_names = [name.split(" ") for name in names]
print(split_names)

# Convert list-of-lists to tuples
rows = [["id", "name", "age"], [1, "Tom", 30], [2, "Amy", 25]]
tuple_rows = [tuple(r) for r in rows]
print(tuple_rows)

# Sort tuple list by second value
data = [(1, 50), (2, 10), (3, 100)]
sorted_tuple = sorted(data, key=lambda x: x[1], reverse=True)
print(sorted_tuple)

# Merge two tuple lists (id, value)
t1 = [(1, 100), (2, 200)]
t2 = [(1, 300), (3, 500)]

merged = {}

for k, v in t1 + t2:
    merged[k] = merged.get(k, 0) + v

print(merged)

# 16. Sum amounts by ID
payments = [(101, 20), (102, 40), (101, 10)]

result = {}
for k, v in payments:
    result[k] = result.get(k, 0) + v
print(result)

# 17. Unique first elements in tuples
records = [(1, 'x'), (2, 'y'), (1, 'z')]
unqiue = [i[0] for i in records]
print(unqiue)

# 18. Convert tuple (lat,long) to string
loc = (40.7128, -74.0060)
print(f"{loc[0]}, {loc[1]}")

# Create mapping of filename → extension
files = ["test.csv", "users.json", "data.parquet"]

mapped_files = {f: f.split(".")[-1] for f in files}
print(mapped_files)

# Count product frequency
products = [100, 200, 100, 300, 200, 100]

# from collections import Counter
# freq = Counter(products)
# print(freq)
frequency = {}
for product_id in products:
    frequency[product_id] = frequency.get(product_id, 0) + 1

print(frequency)

# Group rows by country
rows = [
    ("US", "John"),
    ("IN", "Tarun"),
    ("US", "Emily"),
    ("UK", "George")
]

grouped = {}
for country, name in rows:
    grouped.setdefault(country, []).append(name)

print(grouped)

# Convert list of dicts to dict keyed by id
data = [
  {"id":1,"name":"Tom"},
  {"id":2,"name":"Amy"},
  {"id":3,"name":"Max"}
]

result = {item["id"]: item for item in data}

print(result)

# . Clean dictionary values

user = {"name":"  TARUN  ", "email":"  TARUN@GMAIL.COM "}

cleaned ={ k: v.strip().lower()   for k, v in user.items()}
print(cleaned)

# Replace NULL/None values
profile = {"name":"Tarun","age":None,"country":""}

clean ={}

for k, v in profile.items():
     if v is None or v == "":
         clean[k] = "NA"
     else:
         clean[k] = v

print(clean)

# Sort dictionary by values DESC
d = {'A':30,'B':10,'C':50}

sorted_values = sorted(d.items(), key= lambda x : x[1], reverse= True)
print(sorted_values)

# 35. Frequency of log levels
logs = [
    "INFO: Service started",
    "ERROR: Connection failed",
    "INFO: User login",
    "ERROR: Timeout",
    "INFO: Service stopped"
]

levels = [log.split(":")[0]  for log in logs]

counter ={}
for k in levels:
    counter[k] = counter.get(k,0)+ 1

print(counter)


# merge two dict
dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 25, 'c': 30}

result ={}

for k, v in dict1.items():
    result[k] = v

for k, v in dict2.items():
    result[k] = result.get(k,0)+ v

print(result)

# merge two JSON datasets by customer_id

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

merged_dict = {}

for k in data1:  #  {"customer_id": 101, "name": "Alice", "city": "New York"}
    customer_id = k['customer_id']  # 101
    merged_dict[customer_id] = k

for k in data2:
    customer_id = k['customer_id']

    if customer_id not in merged_dict:
        merged_dict[customer_id] = k

    else:
        merged_dict[customer_id].update(k)

print(merged_dict)

# 10. Calculate total order price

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

df["Order_price"] = df["items"].apply(
       lambda items_list :sum(item["price"]* item["qty"]  for item in items_list)
)

print("\n--- DataFrame with Total Price ---")
print(df)