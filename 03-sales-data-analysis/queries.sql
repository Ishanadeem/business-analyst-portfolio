-- Sales analysis queries (SQLite). Table: orders
-- Each query starts with a "-- Q<n>:" line so analysis.py can run them one by one.

-- Q1: Monthly sales – which months were highest and lowest?
SELECT strftime('%Y-%m', order_date)  AS month,
       COUNT(*)                        AS orders,
       SUM(order_value_pkr)            AS sales_pkr
FROM orders
GROUP BY month
ORDER BY month;

-- Q2: Sales by city – where do most orders come from?
SELECT city,
       COUNT(*)                                        AS orders,
       SUM(order_value_pkr)                            AS sales_pkr,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 1) AS share_of_orders_pct
FROM orders
GROUP BY city
ORDER BY sales_pkr DESC;

-- Q3: Return rate by product – which products come back most often?
SELECT product_category,
       COUNT(*)                                                         AS orders,
       SUM(CASE WHEN returned = 'Yes' THEN 1 ELSE 0 END)                AS returns,
       ROUND(100.0 * SUM(CASE WHEN returned = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS return_rate_pct
FROM orders
GROUP BY product_category
ORDER BY return_rate_pct DESC;

-- Q4: Do late deliveries lead to more returns?
SELECT CASE WHEN delivery_days <= 5 THEN '1. On time (5 days or less)'
            ELSE '2. Late (more than 5 days)' END                      AS delivery,
       COUNT(*)                                                         AS orders,
       ROUND(100.0 * SUM(CASE WHEN returned = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS return_rate_pct
FROM orders
GROUP BY delivery
ORDER BY delivery;

-- Q5: Average delivery time in Karachi vs other cities, before and after September
SELECT CASE WHEN city = 'Karachi' THEN 'Karachi' ELSE 'Other cities' END AS area,
       CASE WHEN order_date < '2025-09-01' THEN '1. Jan-Aug' ELSE '2. Sep-Dec' END AS period,
       COUNT(*)                        AS orders,
       ROUND(AVG(delivery_days), 1)    AS avg_delivery_days
FROM orders
GROUP BY area, period
ORDER BY area, period;

-- Q6: Top 5 repeat customers
SELECT customer_id,
       COUNT(*)              AS orders,
       SUM(order_value_pkr)  AS total_spent_pkr
FROM orders
GROUP BY customer_id
ORDER BY orders DESC, total_spent_pkr DESC
LIMIT 5;

-- Q7: Average order value, and the share of sales from repeat customers (2+ orders)
SELECT ROUND(AVG(order_value_pkr), 0) AS avg_order_value_pkr,
       ROUND(100.0 * SUM(CASE WHEN customer_id IN
              (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*) >= 2)
              THEN order_value_pkr ELSE 0 END) / SUM(order_value_pkr), 1) AS repeat_customer_sales_pct
FROM orders;

-- Q8: Which city caused the drop? Monthly averages, Jan-Sep (9 months) vs Oct-Dec (3 months)
WITH city_avg AS (
    SELECT city,
           SUM(CASE WHEN order_date <  '2025-10-01' THEN 1 ELSE 0 END) / 9.0               AS orders_before,
           SUM(CASE WHEN order_date >= '2025-10-01' THEN 1 ELSE 0 END) / 3.0               AS orders_after,
           SUM(CASE WHEN order_date <  '2025-10-01' THEN order_value_pkr ELSE 0 END) / 9.0 AS sales_before,
           SUM(CASE WHEN order_date >= '2025-10-01' THEN order_value_pkr ELSE 0 END) / 3.0 AS sales_after
    FROM orders
    GROUP BY city
)
SELECT city,
       ROUND(orders_before, 1) AS orders_per_month_before,
       ROUND(orders_after, 1)  AS orders_per_month_after,
       ROUND(sales_before)     AS sales_per_month_before,
       ROUND(sales_after)      AS sales_per_month_after,
       ROUND(100.0 * (sales_before - sales_after)
             / (SELECT SUM(sales_before) - SUM(sales_after) FROM city_avg), 1) AS share_of_drop_pct
FROM city_avg
ORDER BY share_of_drop_pct DESC;
