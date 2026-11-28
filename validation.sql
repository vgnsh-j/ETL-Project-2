-- 1. Row Count Validation (Source vs Target)
SELECT 'Source' AS table_name, COUNT(*) AS row_count FROM source_sales
UNION ALL
SELECT 'Target', COUNT(*) FROM target_sales_clean;

-- 2. Data Integrity: Check Nulls
SELECT COUNT(*) AS null_customers FROM target_sales_clean WHERE customer IS NULL;

-- 3. Aggregation for Power BI Dashboard
SELECT region, SUM(total_amount) AS total_sales, COUNT(order_id) AS orders
FROM target_sales_clean GROUP BY region ORDER BY total_sales DESC;