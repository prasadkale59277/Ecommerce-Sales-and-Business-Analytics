from pathlib import Path
from extract import extract_data
from transform import transform_all
from load import load_to_postgres

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def save_processed_csvs(data: dict):
    data["orders"].to_csv(PROCESSED_DIR / "orders_clean.csv", index=False)
    data["order_items"].to_csv(PROCESSED_DIR / "order_items_clean.csv", index=False)
    data["payments"].to_csv(PROCESSED_DIR / "payments_clean.csv", index=False)
    data["reviews"].to_csv(PROCESSED_DIR / "reviews_clean.csv", index=False)
    data["customers"].to_csv(PROCESSED_DIR / "customers_clean.csv", index=False)
    data["products"].to_csv(PROCESSED_DIR / "products_clean.csv", index=False)
    data["sellers"].to_csv(PROCESSED_DIR / "sellers_clean.csv", index=False)
    data["geolocation"].to_csv(PROCESSED_DIR / "geolocation_clean.csv", index=False)
    data["category_translation"].to_csv(PROCESSED_DIR / "category_translation_clean.csv", index=False)

def main():
    print("1. Extracting raw data...")
    raw_data = extract_data()

    print("2. Transforming each table...")
    transformed_data = transform_all(raw_data)

    print("3. Saving processed CSVs...")
    save_processed_csvs(transformed_data)

    print("4. Loading into PostgreSQL...")
    load_to_postgres(transformed_data)

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    main()

