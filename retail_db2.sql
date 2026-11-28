USE retail_db;
-- DAY 28 - RETAIL SALES ANALYSIS (25 Column Schema)
USE retail_db;

-- 1. Total sales
SELECT SUM(Sales) AS total_sales FROM retail_sales;
-- 2. Total profit
SELECT SUM(Profit) AS total_profit FROM retail_sales;
-- 3. Total orders
SELECT COUNT(DISTINCT Order_ID) AS total_orders FROM retail_sales;
-- 4. Total customers
SELECT COUNT(DISTINCT Customer_ID) AS total_customers FROM retail_sales;

-- 5. Average order value
SELECT AVG(Sales) AS avg_order_value FROM retail_sales;

-- 6. Sales by category
SELECT Category, SUM(Sales) AS total_sales FROM retail_sales GROUP BY Category ORDER BY total_sales DESC;

-- 7. Sales by region
SELECT Region, SUM(Sales) AS total_sales FROM retail_sales GROUP BY Region ORDER BY total_sales DESC;

-- 8. Profit by category
SELECT Category, SUM(Profit) AS total_profit FROM retail_sales GROUP BY Category ORDER BY total_profit DESC;

-- 9. Profit by region
SELECT Region, SUM(Profit) AS total_profit FROM retail_sales GROUP BY Region ORDER BY total_profit DESC;

-- 10. Sales by month
SELECT Year, Month, Month_Name, SUM(Sales) AS monthly_sales FROM retail_sales GROUP BY Year, Month, 
Month_Name ORDER BY Year, Month;

-- 11. Top 10 customers
SELECT Customer_ID, SUM(Sales) AS total_spent FROM retail_sales GROUP BY Customer_ID ORDER BY total_spent DESC LIMIT 10;

-- 12. Repeat customers
SELECT Customer_ID, COUNT(DISTINCT Order_ID) AS order_count FROM retail_sales GROUP BY Customer_ID 
HAVING COUNT(DISTINCT Order_ID) > 1 ORDER BY order_count DESC;

-- 13. Average customer spending [CTE]
WITH customer_spend AS (SELECT Customer_ID, SUM(Sales) AS total_spent FROM retail_sales 
GROUP BY Customer_ID) SELECT AVG(total_spent) AS avg_customer_spending FROM customer_spend;

-- 14. Top products
SELECT Product, SUM(Sales) AS total_sales FROM retail_sales GROUP BY Product 
ORDER BY total_sales DESC LIMIT 10;

-- 15. Bottom products
SELECT Product, SUM(Sales) AS total_sales FROM retail_sales GROUP BY Product ORDER BY total_sales ASC LIMIT 10;


-- 16. Most profitable products
SELECT Product, SUM(Profit) AS total_profit FROM retail_sales GROUP BY Product ORDER BY total_profit DESC LIMIT 10;

-- 17. Customer ranking [RANK()]
SELECT Customer_ID, SUM(Sales) AS total_sales, RANK() OVER (ORDER BY SUM(Sales) DESC) AS customer_rank 
FROM retail_sales GROUP BY Customer_ID;


-- 18. Product ranking [RANK + DENSE_RANK]
WITH prod_sales AS (SELECT Product, SUM(Sales) AS total_sales FROM retail_sales GROUP BY Product)
SELECT Product,
  total_sales,
  RANK() OVER (ORDER BY total_sales DESC) AS product_rank,
  DENSE_RANK() OVER (ORDER BY total_sales DESC) AS d_rank
FROM prod_sales
ORDER BY product_rank;

-- 19. Monthly growth [CTE + LAG()]

WITH monthly_sales AS (SELECT Year, Month, SUM(Sales) AS sales FROM retail_sales GROUP BY Year, Month)
 SELECT Year, Month, sales, LAG(sales) OVER (ORDER BY Year, Month) AS prev_month_sales, 
 ROUND((sales - LAG(sales) OVER (ORDER BY Year, Month)) / LAG(sales) OVER (ORDER BY Year, Month) *100,2) 
 AS growth_percent FROM monthly_sales;
 
 
-- 20. Category ranking
SELECT Category, SUM(Sales) AS total_sales, RANK() OVER (ORDER BY SUM(Sales) DESC) 
AS category_rank FROM retail_sales GROUP BY Category;

-- 21. CASE
SELECT CASE WHEN Profit_Margin > 16 THEN 'High' WHEN Profit_Margin > 14 THEN 'Medium' 
ELSE 'Low' END AS margin_bucket, COUNT(*) AS orders, SUM(Sales) AS total_sales 
FROM retail_sales GROUP BY margin_bucket;


-- 22. WHERE + HAVING
SELECT Category, Region, SUM(Sales) AS sales FROM retail_sales WHERE Year=2022 GROUP BY Category, 
Region HAVING SUM(Sales)>1000000 ORDER BY sales DESC;