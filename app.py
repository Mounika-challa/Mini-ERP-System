import streamlit as st
import pandas as pd
from database import create_tables
from operations import *

create_tables()

st.set_page_config(page_title="Mini ERP", layout="wide")
st.title("🏢 Smart ERP System")

menu = [
    "Dashboard", "Add Product", "View Products",
    "Update Product", "Delete Product",
    "Create Order", "View Sales", "Top Products"
]

choice = st.sidebar.selectbox("Menu", menu)

products = get_products()

# ------------------ DASHBOARD ------------------
if choice == "Dashboard":
    st.subheader("📊 Dashboard")

    total_products = len(products)
    total_stock = sum(p[3] for p in products)
    low_stock = sum(1 for p in products if p[3] <= 5)

    col1, col2, col3 = st.columns(3)
    col1.metric("Products", total_products)
    col2.metric("Stock", total_stock)
    col3.metric("Low Stock", low_stock)

# ------------------ ADD PRODUCT ------------------
elif choice == "Add Product":
    name = st.text_input("Name")
    price = st.number_input("Price")
    stock = st.number_input("Stock")

    if st.button("Add"):
        add_product(name, price, stock)
        st.success("Added!")

# ------------------ VIEW PRODUCTS ------------------
elif choice == "View Products":
    if products:
        df = pd.DataFrame(products, columns=["ID", "Name", "Price", "Stock"])
        st.dataframe(df)

# ------------------ UPDATE PRODUCT ------------------
elif choice == "Update Product":
    if products:
        product_dict = {p[1]: p[0] for p in products}
        selected = st.selectbox("Product", list(product_dict.keys()))

        price = st.number_input("New Price")
        stock = st.number_input("New Stock")

        if st.button("Update"):
            update_product(product_dict[selected], price, stock)
            st.success("Updated!")

# ------------------ DELETE ------------------
elif choice == "Delete Product":
    if products:
        product_dict = {p[1]: p[0] for p in products}
        selected = st.selectbox("Product", list(product_dict.keys()))

        if st.button("Delete"):
            delete_product(product_dict[selected])
            st.warning("Deleted!")

# ------------------ ORDER ------------------
elif choice == "Create Order":
    if products:
        product_dict = {p[1]: p[0] for p in products}
        selected = st.selectbox("Product", list(product_dict.keys()))

        qty = st.number_input("Quantity", min_value=1)

        if st.button("Order"):
            msg = create_order(product_dict[selected], qty)
            st.success(msg)

# ------------------ SALES ------------------
elif choice == "View Sales":
    orders = get_orders()

    if orders:
        df = pd.DataFrame(orders, columns=["Product", "Qty", "Total", "Date"])
        st.dataframe(df)

        st.success(f"Total Sales: ₹{df['Total'].sum()}")

# ------------------ TOP PRODUCTS ------------------
elif choice == "Top Products":
    data = get_top_products()

    if data:
        df = pd.DataFrame(data, columns=["Product", "Sold"])
        st.dataframe(df)
        st.bar_chart(df.set_index("Product"))