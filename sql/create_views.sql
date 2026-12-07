-- =========================================================
-- 1. fact_sales
-- can be used for: revenue / category / seller / geography analysis
-- =========================================================
CREATE OR REPLACE VIEW fact_sales AS
SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    o.order_status,
    o.order_purchase_timestamp,
    o.purchase_date,
    o.purchase_month,
    o.delivery_days,
    o.carrier_days,
    o.is_delivered,
    o.is_late_delivery,

    oi.order_item_id,
    oi.product_id,
    oi.seller_id,
    oi.price,
    oi.freight_value,
    oi.item_revenue,
    oi.item_total_value,

    p.product_category_name,
    ct.product_category_name_english,

    s.seller_city,
    s.seller_state

FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
LEFT JOIN customers c
    ON o.customer_id = c.customer_id
LEFT JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
LEFT JOIN sellers s
    ON oi.seller_id = s.seller_id;


-- =========================================================
-- 2. payment_summary_by_order
-- can be used for: payment type / amount / installments analysis
-- =========================================================
CREATE OR REPLACE VIEW payment_summary_by_order AS
SELECT
    order_id,
    COUNT(*) AS payment_record_count,
    SUM(payment_value) AS total_payment_value,
    AVG(payment_value) AS avg_payment_value,
    MAX(payment_installments) AS max_payment_installments,
    MIN(payment_installments) AS min_payment_installments,
    STRING_AGG(DISTINCT payment_type, ', ') AS payment_types
FROM payments
GROUP BY order_id;


-- =========================================================
-- 3. review_summary_by_order
-- can be used for: review score / satisfaction analysis
-- =========================================================
CREATE OR REPLACE VIEW review_summary_by_order AS
SELECT
    order_id,
    COUNT(*) AS review_record_count,
    AVG(review_score) AS avg_review_score,
    MIN(review_score) AS min_review_score,
    MAX(review_score) AS max_review_score,
    MIN(review_creation_date) AS first_review_date,
    MAX(review_answer_timestamp) AS last_review_answer_ts
FROM reviews
GROUP BY order_id;


-- =========================================================
-- 4. delivery_summary_by_order
-- can be used for: delivery / late delivery analysis
-- =========================================================
CREATE OR REPLACE VIEW delivery_summary_by_order AS
SELECT
    order_id,
    customer_id,
    order_status,
    order_purchase_timestamp,
    purchase_date,
    purchase_month,
    order_approved_at,
    order_delivered_carrier_date,
    order_delivered_customer_date,
    order_estimated_delivery_date,
    delivery_days,
    carrier_days,
    is_delivered,
    is_late_delivery,
    CASE
        WHEN delivery_days IS NULL THEN 'unknown'
        WHEN delivery_days <= 3 THEN '0_3_days'
        WHEN delivery_days <= 7 THEN '4_7_days'
        WHEN delivery_days <= 14 THEN '8_14_days'
        ELSE '15+_days'
    END AS delivery_days_band
FROM orders;


-- =========================================================
-- 5. order_level_summary
-- can be used for: aggregating payment / review / delivery to order level
-- =========================================================
CREATE OR REPLACE VIEW order_level_summary AS
SELECT
    d.order_id,
    d.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    d.order_status,
    d.order_purchase_timestamp,
    d.purchase_date,
    d.purchase_month,
    d.delivery_days,
    d.carrier_days,
    d.is_delivered,
    d.is_late_delivery,
    d.delivery_days_band,

    p.payment_record_count,
    p.total_payment_value,
    p.avg_payment_value,
    p.max_payment_installments,
    p.min_payment_installments,
    p.payment_types,

    r.review_record_count,
    r.avg_review_score,
    r.min_review_score,
    r.max_review_score,
    r.first_review_date,
    r.last_review_answer_ts

FROM delivery_summary_by_order d
LEFT JOIN customers c
    ON d.customer_id = c.customer_id
LEFT JOIN payment_summary_by_order p
    ON d.order_id = p.order_id
LEFT JOIN review_summary_by_order r
    ON d.order_id = r.order_id;


-- =========================================================
-- 6. customer_order_summary
-- can be used for: repurchase / CLV / customer quality analysis
-- =========================================================
CREATE OR REPLACE VIEW customer_order_summary AS
SELECT
    c.customer_unique_id,
    MIN(d.order_purchase_timestamp) AS first_purchase_ts,
    MAX(d.order_purchase_timestamp) AS last_purchase_ts,
    COUNT(DISTINCT d.order_id) AS total_orders,
    SUM(ols.total_payment_value) AS total_spent,
    AVG(ols.total_payment_value) AS avg_order_value,
    AVG(ols.avg_review_score) AS avg_customer_review_score,
    AVG(CASE WHEN ols.is_late_delivery = 1 THEN 1.0 ELSE 0.0 END) AS late_delivery_rate
FROM customers c
JOIN delivery_summary_by_order d
    ON c.customer_id = d.customer_id
LEFT JOIN order_level_summary ols
    ON d.order_id = ols.order_id
GROUP BY c.customer_unique_id;
