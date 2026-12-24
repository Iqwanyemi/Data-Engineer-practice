1.
from collections import Counter
customers = [
    {"name": "Amit", "city": "Patna"},
    {"name": "Rahul", "city": "Delhi"},
    {"name": "Neha", "city": "Patna"},
    {"name": "Priya", "city": "Mumbai"},
    {"name": "Raj", "city": "Delhi"}
]

city_counts = Counter(customer["city"] for customer in customers)
print(dict(city_counts))
