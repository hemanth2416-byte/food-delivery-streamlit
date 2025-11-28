# 🍔 Food Delivery Analytics Platform  
### **ETL Pipeline • Data Warehouse • DBT • Streamlit Dashboard • Cloud Deployment**

🚀 **Live Dashboard:**  
👉 https://food-delivery-app-n7ksukirxfhyybxek4m33f.streamlit.app/

---

# 📌 1. Overview

This project is a complete **end-to-end Data Engineering and Analytics Engineering platform**, inspired by modern food delivery apps like **Uber Eats, Swiggy, DoorDash**.

It includes:

- **OLTP schema** for food delivery operations  
- **Python ETL pipeline** loading data into PostgreSQL  
- **Data Warehouse** (PostgreSQL: food_dw)  
- **DBT transformation layer**  
  (staging → dimensions → facts → marts)  
- **Interactive Streamlit dashboard** pulling data via CSV snapshots  
- **Cloud deployment (Streamlit Cloud)** with a public shareable link  

This project demonstrates a complete **DE + AE skillset**.

---

# 📌 2. Architecture

scss
Copy code
            ┌────────────────────────────┐
            │     OLTP Source Tables     │
            │  (users, orders, items...) │
            └─────────────┬──────────────┘
                          │
                          ▼
               ┌──────────────────┐
               │     Python ETL   │
               │  (psycopg2, SQL) │
               └──────────┬───────┘
                          │
                          ▼
            ┌────────────────────────────┐
            │     PostgreSQL Warehouse    │
            │       (food_dw schema)      │
            └─────────────┬──────────────┘
                          │
                          ▼
                 ┌────────────────┐
                 │      DBT       │
                 │ staging → dim  │
                 │ facts → marts  │
                 └────────┬───────┘
                          │
                          ▼
      ┌──────────────────────────────────────────────┐
      │       CSV Snapshots for Streamlit Cloud       │
      └──────────────────────┬────────────────────────┘
                             │
                             ▼
           ┌────────────────────────────────┐
           │     Streamlit Dashboard         │
           │   (4 analytic pages, Plotly)    │
           └────────────────────────────────┘
yaml
Copy code

---

# 📌 3. Database Design (OLTP Schema)

### **ER Diagram (Text Representation)**

Users (user_id PK)
↑
│
Orders (order_id PK, user_id FK, restaurant_id FK, created_at)
│
↓
Order_Items (order_item_id PK, order_id FK, item_id FK, qty)

Restaurants (restaurant_id PK)
↑
│
Menu_Items (item_id PK, restaurant_id FK, price)

Payments (payment_id PK, order_id FK, amount, method)

markdown
Copy code

---

# 📌 4. Data Warehouse (DW)

Built using **PostgreSQL + DBT**.

### ✔ Staging Models
`stg_users`, `stg_orders`, `stg_menu_items`, `stg_restaurants`, etc.

### ✔ Dimension Models
- `dim_users`
- `dim_restaurants`
- `dim_items`
- `dim_date`

### ✔ Fact Models
- `fact_orders`
- `fact_order_items`
- `fact_payments`
- `fact_delivery`

### ✔ Marts
- `orders_daily_revenue`
- `restaurant_revenue`
- `item_sales`

---

# 📌 5. DBT Lineage Graph

stg_users ──────▶ dim_users ──────▶ fact_orders
└──────▶ fact_payments

stg_restaurants ─▶ dim_restaurants ─▶ fact_orders

stg_menu_items ─▶ dim_items ─────▶ fact_order_items

stg_orders ────────────────▶ fact_orders ───▶ orders_daily_revenue
stg_order_items ───────────▶ fact_order_items ─▶ item_sales
stg_payments ──────────────▶ fact_payments
stg_orders ────────────────▶ fact_delivery

yaml
Copy code

---

# 📌 6. Streamlit Dashboard (Live)

🌍 **Live App:**  
### 👉 https://food-delivery-app-n7ksukirxfhyybxek4m33f.streamlit.app/

### Includes 4 Pages:

### ✔ **1. Overview**
- Daily revenue trend  
- Top restaurants by revenue  
- Top items by quantity  
- KPIs  

### ✔ **2. Delivery Performance**
- Average delivery time  
- Delivery time distribution  
- Raw delivery data  

### ✔ **3. Payment Analysis**
- Payment method breakdown (pie chart)  
- Payment table  

### ✔ **4. Raw Data Viewer**
- Browse mart tables interactively  

---

# 📌 7. Tech Stack

| Layer | Technology |
|-------|------------|
| ETL | Python, psycopg2, pandas |
| DW | PostgreSQL |
| Transformations | DBT |
| Visualization | Streamlit + Plotly |
| Deployment | Streamlit Cloud |
| Version Control | GitHub |

---

# 📌 8. Project Folder Structure

food-delivery-streamlit/
│
├── app.py # Streamlit dashboard
├── requirements.txt # Cloud dependencies
│
├── data/ # CSV snapshots from DBT marts
│ ├── orders_daily_revenue.csv
│ ├── restaurant_revenue.csv
│ ├── item_sales.csv
│ ├── fact_delivery.csv
│ └── fact_payments.csv
│
├── etl_scripts/ # Python ETL (optional)
└── dbt_project/ # DBT folder (optional)

yaml
Copy code

---

# 📌 9. Running the Project Locally

### Install dependencies
pip install -r requirements.txt

shell
Copy code

### Run the Streamlit app
streamlit run app.py

yaml
Copy code

Dashboard opens at:
http://localhost:8501

yaml
Copy code

---

# 📌 10. Future Enhancements

- Add date filters, restaurant filters  
- Deploy DW to cloud (Neon/Supabase)  
- Use Airflow/Prefect for ETL  
- Build Kafka + real-time Fraud Detection  
- Add LLM Insights Layer (“Ask Your Data”)  
- Add Docker deployment  

---

# 📌 11. Author

**Hemanth Kumar**  
GitHub: https://github.com/hemanth2416-byte  
Streamlit App: https://food-delivery-app-n7ksukirxfhyybxek4m33f.streamlit.app/

---

# ⭐ If you like this project, please ⭐ star the repo!
