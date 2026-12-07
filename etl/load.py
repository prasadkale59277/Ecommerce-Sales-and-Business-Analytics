from sqlalchemy import create_engine

def get_engine():
    engine = create_engine("postgresql://username:password@localhost:5432/ecommerce_db")
    return engine

def load_to_postgres(data: dict):
    engine = get_engine()

    data["orders"].to_sql("orders", engine, if_exists="replace", index=False)
    data["order_items"].to_sql("order_items", engine, if_exists="replace", index=False)
    data["payments"].to_sql("payments", engine, if_exists="replace", index=False)
    data["reviews"].to_sql("reviews", engine, if_exists="replace", index=False)
    data["customers"].to_sql("customers", engine, if_exists="replace", index=False)
    data["products"].to_sql("products", engine, if_exists="replace", index=False)
    data["sellers"].to_sql("sellers", engine, if_exists="replace", index=False)
    data["geolocation"].to_sql("geolocation", engine, if_exists="replace", index=False)
    data["category_translation"].to_sql("category_translation", engine, if_exists="replace", index=False)

    print("All transformed tables loaded into PostgreSQL.")