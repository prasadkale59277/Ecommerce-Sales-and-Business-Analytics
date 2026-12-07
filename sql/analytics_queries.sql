-- =========================================================
-- 1. Monthly revenue trend
-- Question: How do revenue, order count, and customer count change over time by month?
-- Source: fact_sales
-- =========================================================
SELECT
    purchase_month,
    SUM(item_total_value) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM fact_sales
GROUP BY purchase_month
ORDER BY purchase_month;


-- =========================================================
-- 2. Category sales performance
-- Question: Which product categories generate the highest revenue?
-- Source: fact_sales
-- =========================================================
SELECT
    COALESCE(product_category_name_english, product_category_name, 'unknown') AS category,
    SUM(item_total_value) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_unique_id) AS unique_customers
FROM fact_sales
GROUP BY category
ORDER BY total_revenue DESC;


-- =========================================================
-- 3. Customer state sales
-- Question: How does revenue and order volume vary by customer state?
-- Source: fact_sales
-- =========================================================
SELECT
    customer_state,
    SUM(item_total_value) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM fact_sales
GROUP BY customer_state
ORDER BY total_revenue DESC;


-- =========================================================
-- 4. Seller performance
-- Question: Which sellers generate the highest revenue?
-- Source: fact_sales
-- =========================================================
SELECT
    seller_id,
    seller_state,
    SUM(item_total_value) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT product_id) AS total_products
FROM fact_sales
GROUP BY seller_id, seller_state
ORDER BY total_revenue DESC
LIMIT 50;


-- =========================================================
-- 5. Freight share by category
-- Question: What proportion of total order value comes from freight costs by category?
-- Source: fact_sales
-- =========================================================
SELECT
    COALESCE(product_category_name_english, product_category_name, 'unknown') AS category,
    SUM(price) AS total_item_price,
    SUM(freight_value) AS total_freight,
    SUM(item_total_value) AS total_value,
    CASE
        WHEN SUM(item_total_value) = 0 THEN NULL
        ELSE SUM(freight_value) / SUM(item_total_value)
    END AS freight_share
FROM fact_sales
GROUP BY category
ORDER BY total_value DESC;


-- =========================================================
-- 6. Payment type summary
-- Question: What is the distribution of payment methods across orders?
-- Source: order_level_summary
-- =========================================================
SELECT
    payment_types,
    COUNT(*) AS order_count,
    SUM(total_payment_value) AS total_payment_value,
    AVG(total_payment_value) AS avg_payment_value
FROM order_level_summary
GROUP BY payment_types
ORDER BY total_payment_value DESC;


-- =========================================================
-- 7. Installments analysis
-- Question: How does the number of payment installments relate to order value?
-- Source: order_level_summary
-- =========================================================
SELECT
    max_payment_installments AS payment_installments,
    COUNT(*) AS order_count,
    AVG(total_payment_value) AS avg_payment_value,
    SUM(total_payment_value) AS total_payment_value
FROM order_level_summary
GROUP BY max_payment_installments
ORDER BY payment_installments;


-- =========================================================
-- 8. Review score distribution
-- Question: What is the distribution of review scores across orders?
-- Source: order_level_summary
-- =========================================================
SELECT
    ROUND(avg_review_score, 1) AS review_score,
    COUNT(*) AS order_count
FROM order_level_summary
WHERE avg_review_score IS NOT NULL
GROUP BY ROUND(avg_review_score, 1)
ORDER BY review_score;


-- =========================================================
-- 9. Late delivery vs review score
-- Question: Does late delivery negatively affect customer review scores?
-- Source: order_level_summary
-- =========================================================
SELECT
    is_late_delivery,
    AVG(avg_review_score) AS avg_review_score,
    COUNT(*) AS order_count
FROM order_level_summary
WHERE avg_review_score IS NOT NULL
GROUP BY is_late_delivery;


-- =========================================================
-- 10. Delivery time band vs review score
-- Question: How does customer satisfaction vary across different delivery time bands?
-- Source: order_level_summary
-- =========================================================
SELECT
    delivery_days_band,
    AVG(avg_review_score) AS avg_review_score,
    COUNT(*) AS order_count
FROM order_level_summary
WHERE avg_review_score IS NOT NULL
GROUP BY delivery_days_band
ORDER BY order_count DESC;


-- =========================================================
-- 11. Repeat purchase distribution
-- Question: What is the distribution of repeat purchases among customers?
-- Source: customer_order_summary
-- =========================================================
SELECT
    total_orders,
    COUNT(*) AS customer_count
FROM customer_order_summary
GROUP BY total_orders
ORDER BY total_orders;


-- =========================================================
-- 12. Top high-value customers
-- Question: Which customers contribute the highest total revenue?
-- Source: customer_order_summary
-- =========================================================
SELECT
    customer_unique_id,
    total_orders,
    total_spent,
    avg_order_value,
    avg_customer_review_score,
    late_delivery_rate
FROM customer_order_summary
ORDER BY total_spent DESC
LIMIT 50;


-- =========================================================
-- 13. Customer value segmentation
-- Question: How do customer segments differ in spending behavior and satisfaction?
-- Source: customer_order_summary
-- =========================================================
SELECT
    CASE
        WHEN total_spent < 100 THEN 'low_value'
        WHEN total_spent < 500 THEN 'mid_value'
        ELSE 'high_value'
    END AS customer_value_band,
    COUNT(*) AS customer_count,
    AVG(total_orders) AS avg_orders,
    AVG(avg_order_value) AS avg_order_value,
    AVG(avg_customer_review_score) AS avg_review_score
FROM customer_order_summary
GROUP BY customer_value_band
ORDER BY customer_count DESC;

