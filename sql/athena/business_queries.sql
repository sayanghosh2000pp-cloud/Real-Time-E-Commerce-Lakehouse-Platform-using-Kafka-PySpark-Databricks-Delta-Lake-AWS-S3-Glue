-- Daily Revenue Trend
SELECT order_date, net_revenue, total_orders, avg_order_value
FROM ecommerce_gold_daily_sales
ORDER BY order_date DESC;

-- Top Selling Products
SELECT product_name, category, total_sales, units_sold, category_sales_rank
FROM ecommerce_gold_product_sales
WHERE category_sales_rank <= 5
ORDER BY category, category_sales_rank;

-- Revenue KPI
SELECT
    SUM(net_revenue) AS total_revenue,
    SUM(total_orders) AS total_orders,
    ROUND(SUM(net_revenue) / NULLIF(SUM(total_orders), 0), 2) AS overall_avg_order_value
FROM ecommerce_gold_daily_sales;
