"""
Creates the SAMPLE dataset used in this case study (data/orders.csv).
The data is made up for practice. A fixed random seed means it is the same every time.
"""
import csv
import os
import random
from datetime import date, timedelta

random.seed(42)

CITIES = {"Lahore": 0.35, "Karachi": 0.30, "Islamabad": 0.15, "Faisalabad": 0.10, "Multan": 0.10}
PRODUCTS = {  # category: (min price, max price) in PKR
    "Shirts": (1800, 3500),
    "Kurtas": (2500, 6000),
    "Jeans": (2800, 5000),
    "Shoes": (3500, 8000),
    "Shawls": (2000, 7000),
    "Accessories": (500, 1500),
}
# Order attempts per month in 2025 (fairly steady all year).
ORDERS_PER_MONTH = [27, 25, 30, 29, 31, 28, 30, 32, 29, 30, 28, 31]
# Story: from September a new courier makes Karachi deliveries slow. From October,
# most Karachi customers stop ordering (only 35% of their usual orders still happen).
KARACHI_KEEP_FROM_OCT = 0.35

customers = [f"C{n:03d}" for n in range(1, 121)]
loyal = customers[:25]  # a small group that orders often

rows = []
order_id = 1001
for month, n_orders in enumerate(ORDERS_PER_MONTH, start=1):
    for _ in range(n_orders):
        day = random.randint(1, 28)
        order_date = date(2025, month, day)
        city = random.choices(list(CITIES), weights=CITIES.values())[0]
        if city == "Karachi" and month >= 10 and random.random() > KARACHI_KEEP_FROM_OCT:
            continue  # this Karachi customer did not order
        category = random.choice(list(PRODUCTS))
        if category == "Shawls" and month in (5, 6, 7, 8):  # few shawls in summer
            category = "Shirts"
        lo, hi = PRODUCTS[category]
        unit_price = round(random.randint(lo, hi), -2)
        quantity = random.choices([1, 2, 3], weights=[70, 22, 8])[0]

        # Delivery: normally 2-4 days. From September a new courier in Karachi is much slower.
        if city == "Karachi" and month >= 9:
            delivery_days = random.randint(5, 9)
        elif city in ("Multan", "Faisalabad"):
            delivery_days = random.randint(3, 5)
        else:
            delivery_days = random.randint(2, 4)

        # Returns: more likely when delivery is late, and for shoes (size problems).
        p_return = 0.07
        if delivery_days > 5:
            p_return += 0.40
        if category == "Shoes":
            p_return += 0.10
        returned = "Yes" if random.random() < p_return else "No"

        customer_id = random.choice(loyal) if random.random() < 0.35 else random.choice(customers)
        rows.append({
            "order_id": order_id,
            "order_date": order_date.isoformat(),
            "customer_id": customer_id,
            "city": city,
            "product_category": category,
            "quantity": quantity,
            "unit_price_pkr": unit_price,
            "order_value_pkr": unit_price * quantity,
            "delivery_days": delivery_days,
            "returned": returned,
        })
        order_id += 1

rows.sort(key=lambda r: (r["order_date"], r["order_id"]))
for i, r in enumerate(rows, start=1001):  # number orders in date order
    r["order_id"] = i
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "orders.csv")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} orders to {out}")
