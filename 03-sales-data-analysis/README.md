# Online Store – Sales Data Analysis (SQL + Python)

> Portfolio case study · fictional store · **simulated data** · by Isha Nadeem

## 1. The business question
**StyleKart** is a small online clothing store in Pakistan. The owner noticed that sales in the
last 3 months of 2025 were lower than usual and asked:

> **"Why did sales drop, and what should we do about it?"**

## 2. The data
One file, [`data/orders.csv`](data/orders.csv): **330 orders from January to December 2025**.

| Column | Meaning |
|---|---|
| `order_id` | Unique order number |
| `order_date` | Date of the order |
| `customer_id` | Customer code |
| `city` | Lahore, Karachi, Islamabad, Faisalabad or Multan |
| `product_category` | Shirts, Kurtas, Jeans, Shoes, Shawls, Accessories |
| `quantity`, `unit_price_pkr`, `order_value_pkr` | How many, price per item, total (PKR) |
| `delivery_days` | Days from order to delivery |
| `returned` | Yes / No |

The orders are **simulated** with [`generate_data.py`](generate_data.py), so the project can be shared publicly.
The slow courier in Karachi and its effects are built into the data. The exercise is to find them
with SQL and explain them to the owner.

## 3. How I analysed it
1. Loaded the CSV into a SQLite database
2. Wrote **8 SQL queries**, each answering one business question ([`queries.sql`](queries.sql))
3. Made 4 charts with Python (pandas + matplotlib) ([`analysis.py`](analysis.py))
4. Turned the results into recommendations for the owner

## 4. Findings

### Finding 1 – Sales fell by about 19% in Oct–Dec
| Period | Avg orders / month | Avg sales / month (PKR) |
|---|---|---|
| Jan – Sep | 29 | 143,667 |
| Oct – Dec | 23 | 116,867 |

The **average order value stayed about the same** (around PKR 5,000), so the drop came from
**fewer orders**, not smaller ones.

![Monthly sales](charts/1-sales.png)

### Finding 2 – Most of the drop came from Karachi
| City | Orders / month (Jan–Sep) | Orders / month (Oct–Dec) |
|---|---|---|
| **Karachi** | **6.6** | **2.0** |
| Lahore | 10.8 | 9.0 |
| Islamabad | 5.1 | 4.7 |
| Multan | 3.6 | 5.0 |
| Faisalabad | 3.0 | 2.3 |

Karachi sales fell from about PKR 33,900 to PKR 11,000 a month. That is **about 86% of the whole drop** (query Q8).

### Finding 3 – Karachi deliveries became much slower from September
In September the store started using a new courier in Karachi.

| Area | Avg delivery (Jan–Aug) | Avg delivery (Sep–Dec) |
|---|---|---|
| **Karachi** | 3.1 days | **7.4 days** |
| Other cities | 3.2 days | 3.5 days |

![Delivery time](charts/3-karachi.png)

### Finding 4 – Late orders are returned much more often
| Delivery | Orders | Return rate |
|---|---|---|
| On time (5 days or less) | 318 | 6.3% |
| **Late (more than 5 days)** | 12 | **25.0%** |

All 12 late orders were in Karachi, and Karachi's return rate went from **5.9% to 21.4%**.
Only 12 orders were late, so this is a **strong warning sign rather than proof**. It should be
confirmed with more data.

![Returns by delivery time](charts/2-late.png)

### Finding 5 – Other useful facts
- **Shoes** have the highest return rate (**13.5%**), probably because of size problems.
- **Lahore** is the biggest market (**37.6%** of orders).
- **Repeat customers** (2 or more orders) bring in **88% of sales**, so losing them hurts a lot.
- Average order value: **PKR 4,981**.

![Returns by product](charts/4-products.png)

## 5. Recommendations for the owner

| # | Recommendation | Why |
|---|---|---|
| 1 | **Fix Karachi delivery first:** go back to the old courier or add a second one, with a target of 4 days or less | Slow delivery started right before Karachi orders dropped, and late orders are returned 4× more often |
| 2 | **Win back Karachi customers:** send a "sorry" discount or free delivery to Karachi customers who ordered in Jan–Aug | Repeat customers bring 88% of sales |
| 3 | **Add a size guide for shoes** | Shoes have the highest return rate |
| 4 | **Track delivery time every week** by city, with an alert if it goes above 5 days | Slow deliveries ran from September to December, four months |

**Next step:** after the courier fix, compare Karachi orders and returns month by month to confirm the improvement.

## 6. How to run it
```bash
pip install pandas matplotlib
python generate_data.py   # creates data/orders.csv
python analysis.py        # runs the SQL queries and saves the charts
```

## 7. Skills shown
SQL (GROUP BY, CASE, sub-queries) · Python (pandas, matplotlib) · Data analysis · Finding the root cause · Business recommendations · KPIs
