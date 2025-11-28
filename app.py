import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Food Delivery Analytics",
    layout="wide",
    page_icon="🍔"
)

# -------------------- LOAD CSV DATA --------------------

@st.cache_data
def load_csv(path):
    return pd.read_csv(path)

df_daily = load_csv("data/orders_daily_revenue.csv")
df_rest = load_csv("data/restaurant_revenue.csv")
df_items = load_csv("data/item_sales.csv")
df_del = load_csv("data/fact_delivery.csv")
df_pay = load_csv("data/fact_payments.csv")

# -------------------- SIDEBAR NAV -----------------------

st.sidebar.title("📊 Navigation")
page = st.sidebar.radio(
    "Go to:",
    ["Overview", "Delivery Performance", "Payment Analysis", "Raw Data Viewer"]
)

# -------------------- OVERVIEW PAGE ---------------------

if page == "Overview":
    st.title("🍔 Food Delivery Analytics Dashboard")
    st.write("Data loaded from DBT marts and cached as CSV files.")

    # KPIs
    st.subheader("📌 Key Metrics")
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"${df_daily['daily_revenue'].sum():,.2f}")
    col2.metric("Total Orders", df_rest["total_orders"].sum())
    col3.metric("Top Restaurant Revenue", f"${df_rest.iloc[0]['total_revenue']:,.2f}")

    # Daily Revenue
    st.subheader("📈 Daily Revenue Trend")
    fig = px.line(df_daily, x="order_date", y="daily_revenue", markers=True)
    st.plotly_chart(fig, use_container_width=True)

    # Restaurant Revenue
    st.subheader("🏆 Top Restaurants by Revenue")
    fig2 = px.bar(df_rest, x="restaurant_name", y="total_revenue")
    st.plotly_chart(fig2, use_container_width=True)

    # Item Sales
    st.subheader("🍟 Top Selling Items (Quantity)")
    fig3 = px.bar(df_items, x="item_name", y="total_quantity_sold")
    st.plotly_chart(fig3, use_container_width=True)

# -------------------- DELIVERY PAGE ---------------------

elif page == "Delivery Performance":
    st.title("🚚 Delivery Performance")

    col1, col2 = st.columns(2)
    col1.metric("Average Delivery Time", f"{df_del['delivery_time_minutes'].mean():.2f} min")
    col2.metric("Fastest Delivery", f"{df_del['delivery_time_minutes'].min():.2f} min")

    st.subheader("⏱ Delivery Time Distribution")
    fig_del = px.histogram(df_del, x="delivery_time_minutes", nbins=20)
    st.plotly_chart(fig_del, use_container_width=True)

    st.subheader("Raw Delivery Data")
    st.dataframe(df_del)

# -------------------- PAYMENT PAGE -----------------------

elif page == "Payment Analysis":
    st.title("💳 Payment Analysis")

    st.subheader("Payment Method Breakdown")
    fig_pay = px.pie(df_pay, names="payment_method", values="amount")
    st.plotly_chart(fig_pay, use_container_width=True)

    st.subheader("📋 Payments Table")
    st.dataframe(df_pay)

# -------------------- RAW DATA VIEWER --------------------

elif page == "Raw Data Viewer":
    st.title("📄 Raw Data Viewer")

    option = st.selectbox("Select a table:", [
        "orders_daily_revenue",
        "restaurant_revenue",
        "item_sales",
        "fact_delivery",
        "fact_payments"
    ])

    df_map = {
        "orders_daily_revenue": df_daily,
        "restaurant_revenue": df_rest,
        "item_sales": df_items,
        "fact_delivery": df_del,
        "fact_payments": df_pay
    }

    st.dataframe(df_map[option], use_container_width=True)


