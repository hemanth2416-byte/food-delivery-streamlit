import psycopg2
import pandas as pd

# Connect to your warehouse
conn = psycopg2.connect(
    host="localhost",
    database="food_dw",
    user="postgres",
    password="postgres"
)

queries = {
    "orders_daily_revenue": "SELECT * FROM mart.orders_daily_revenue",
    "restaurant_revenue": "SELECT * FROM mart.restaurant_revenue",
    "item_sales": "SELECT * FROM mart.item_sales",
    "fact_delivery": "SELECT * FROM mart.fact_delivery",
    "fact_payments": "SELECT * FROM mart.fact_payments"
}

# Export each CSV
for name, query in queries.items():
    df = pd.read_sql(query, conn)
    df.to_csv(f"data/{name}.csv", index=False)
    print(f"Exported: data/{name}.csv")

conn.close()
print("All CSV exports completed successfully!")
