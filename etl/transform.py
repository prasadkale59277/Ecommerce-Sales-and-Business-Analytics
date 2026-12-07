import pandas as pd
import numpy as np

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]
    return df

def safe_to_datetime(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    df = df.copy()
    for col in cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

def safe_to_numeric(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    df = df.copy()
    for col in cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df

def transform_orders(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = safe_to_datetime(df, [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ])

    df = df.drop_duplicates(subset=["order_id"])
    df = df.dropna(subset=["order_id", "customer_id"])

    df["purchase_date"] = df["order_purchase_timestamp"].dt.date
    df["purchase_month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

    df["delivery_days"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days

    df["carrier_days"] = (
        df["order_delivered_carrier_date"] - df["order_purchase_timestamp"]
    ).dt.days

    df["is_delivered"] = np.where(df["order_status"] == "delivered", 1, 0)

    df["is_late_delivery"] = np.where(
        (df["order_delivered_customer_date"].notna()) &
        (df["order_estimated_delivery_date"].notna()) &
        (df["order_delivered_customer_date"] > df["order_estimated_delivery_date"]),
        1, 0
    )

    return df

def transform_order_items(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = safe_to_datetime(df, ["shipping_limit_date"])
    df = safe_to_numeric(df, ["price", "freight_value", "order_item_id"])

    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "product_id", "seller_id", "price", "freight_value"])

    df["item_revenue"] = df["price"]
    df["item_total_value"] = df["price"] + df["freight_value"]

    return df

def transform_payments(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = safe_to_numeric(df, ["payment_sequential", "payment_installments", "payment_value"])

    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "payment_type", "payment_value"])

    return df

def transform_reviews(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = safe_to_datetime(df, ["review_creation_date", "review_answer_timestamp"])
    df = safe_to_numeric(df, ["review_score"])

    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "review_score"])

    return df

def transform_customers(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)

    df = df.drop_duplicates(subset=["customer_id"])
    df = df.dropna(subset=["customer_id", "customer_unique_id"])

    return df

def transform_products(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)

    numeric_cols = [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
    df = safe_to_numeric(df, numeric_cols)

    df = df.drop_duplicates(subset=["product_id"])
    df = df.dropna(subset=["product_id"])

    return df

def transform_sellers(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)

    df = df.drop_duplicates(subset=["seller_id"])
    df = df.dropna(subset=["seller_id"])

    return df

def transform_geolocation(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = safe_to_numeric(df, [
        "geolocation_zip_code_prefix",
        "geolocation_lat",
        "geolocation_lng"
    ])

    df = df.dropna(subset=[
        "geolocation_zip_code_prefix",
        "geolocation_lat",
        "geolocation_lng"
    ])

    geo_zip = (
        df.groupby("geolocation_zip_code_prefix", as_index=False)
          .agg(
              geolocation_lat=("geolocation_lat", "mean"),
              geolocation_lng=("geolocation_lng", "mean"),
              geolocation_city=("geolocation_city", "first"),
              geolocation_state=("geolocation_state", "first")
          )
    )

    return geo_zip

def transform_category_translation(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = df.drop_duplicates(subset=["product_category_name"])
    df = df.dropna(subset=["product_category_name", "product_category_name_english"])
    return df

def transform_all(data: dict) -> dict:
    return {
        "orders": transform_orders(data["orders"]),
        "order_items": transform_order_items(data["order_items"]),
        "payments": transform_payments(data["payments"]),
        "reviews": transform_reviews(data["reviews"]),
        "customers": transform_customers(data["customers"]),
        "products": transform_products(data["products"]),
        "sellers": transform_sellers(data["sellers"]),
        "geolocation": transform_geolocation(data["geolocation"]),
        "category_translation": transform_category_translation(data["category_translation"]),
    }
