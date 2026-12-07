import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

engine = create_engine("postgresql://username:password@localhost:5432/ecommerce_db")

queries = {
    "monthly_revenue": """
        SELECT
            purchase_month,
            SUM(item_total_value) AS total_revenue,
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(DISTINCT customer_unique_id) AS total_customers
        FROM fact_sales
        GROUP BY purchase_month
        ORDER BY purchase_month;
    """,

    "category_sales": """
        SELECT
            COALESCE(product_category_name_english, product_category_name, 'unknown') AS category,
            SUM(item_total_value) AS total_revenue,
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(DISTINCT customer_unique_id) AS unique_customers
        FROM fact_sales
        GROUP BY category
        ORDER BY total_revenue DESC;
    """,

    "state_sales": """
        SELECT
            customer_state,
            SUM(item_total_value) AS total_revenue,
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(DISTINCT customer_unique_id) AS total_customers
        FROM fact_sales
        GROUP BY customer_state
        ORDER BY total_revenue DESC;
    """,

    "seller_performance": """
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
    """,

    "freight_share_by_category": """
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
    """,

    "payment_summary": """
        SELECT
            payment_types,
            COUNT(*) AS order_count,
            SUM(total_payment_value) AS total_payment_value,
            AVG(total_payment_value) AS avg_payment_value
        FROM order_level_summary
        GROUP BY payment_types
        ORDER BY total_payment_value DESC;
    """,

    "installments_analysis": """
        SELECT
            max_payment_installments AS payment_installments,
            COUNT(*) AS order_count,
            AVG(total_payment_value) AS avg_payment_value,
            SUM(total_payment_value) AS total_payment_value
        FROM order_level_summary
        GROUP BY max_payment_installments
        ORDER BY payment_installments;
    """,

    "review_distribution": """
        SELECT
            ROUND(avg_review_score, 1) AS review_score,
            COUNT(*) AS order_count
        FROM order_level_summary
        WHERE avg_review_score IS NOT NULL
        GROUP BY ROUND(avg_review_score, 1)
        ORDER BY review_score;
    """,

    "review_delivery_summary": """
        SELECT
            is_late_delivery,
            AVG(avg_review_score) AS avg_review_score,
            COUNT(*) AS order_count
        FROM order_level_summary
        WHERE avg_review_score IS NOT NULL
        GROUP BY is_late_delivery;
    """,

    "delivery_band_review": """
        SELECT
            delivery_days_band,
            AVG(avg_review_score) AS avg_review_score,
            COUNT(*) AS order_count
        FROM order_level_summary
        WHERE avg_review_score IS NOT NULL
        GROUP BY delivery_days_band
        ORDER BY order_count DESC;
    """,

    "customer_repeat_purchase": """
        SELECT
            total_orders,
            COUNT(*) AS customer_count
        FROM customer_order_summary
        GROUP BY total_orders
        ORDER BY total_orders;
    """,

    "top_customers": """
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
    """,

    "customer_segmentation": """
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
    """
}

for file_name, query in queries.items():
    df = pd.read_sql(query, engine)
    df.to_csv(OUTPUT_DIR / f"{file_name}.csv", index=False)

print("All analytics CSV files exported successfully.")

