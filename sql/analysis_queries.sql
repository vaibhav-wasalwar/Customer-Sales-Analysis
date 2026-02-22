-- Total Revenue
SELECT SUM(total_amount) AS total_revenue FROM sales;

-- Monthly Revenue
SELECT month, SUM(total_amount) AS monthly_revenue
FROM sales
GROUP BY month
ORDER BY month;

-- Top 5 Customers
SELECT customer_id, SUM(total_amount) AS total_spent
FROM sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 5;

-- Average Order Value
SELECT AVG(total_amount) AS avg_order_value FROM sales;
