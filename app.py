import streamlit as st
import csv
import os

st.set_page_config(page_title="Inventory Management System", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background-color: #e0e0e0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Session state acts as the in-memory "Inventory" (vector<Product>)
# ---------------------------------------------------------
if "products" not in st.session_state:
    st.session_state.products = []  # each product is a dict: id, name, category, price, quantity


def find_product(product_id):
    for p in st.session_state.products:
        if p["id"] == product_id:
            return p
    return None


def add_product(product_id, name, category, price, quantity):
    if find_product(product_id) is not None:
        st.error("Id already Exist.")
        return
    st.session_state.products.append({
        "id": product_id,
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    })
    st.success("Product added successfully.")


def remove_product(product_id):
    product = find_product(product_id)
    if product is None:
        st.error("Id does not exist")
        return
    st.session_state.products.remove(product)
    st.success("Product removed successfully.")


def update_product(product_id, name, category, price, quantity):
    product = find_product(product_id)
    if product is None:
        st.error("ID does not exist.")
        return
    product["name"] = name
    product["category"] = category
    product["price"] = price
    product["quantity"] = quantity
    st.success("Product updated successfully.")


def save_inventory_to_file(filename):
    # Matches original: opened in append mode, writes id,name,category,price,quantity
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        for p in st.session_state.products:
            writer.writerow([p["id"], p["name"], p["category"], p["price"], p["quantity"]])
    st.success("Inventory saved to file.")


def load_inventory_from_file(filename):
    if not os.path.exists(filename):
        st.error(f"Error: Could not open file {filename}")
        return
    with open(filename, "r", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) != 5:
                continue
            product_id = int(row[0])
            name = row[1]
            category = row[2]
            price = float(row[3])
            quantity = int(row[4])
            st.session_state.products.append({
                "id": product_id,
                "name": name,
                "category": category,
                "price": price,
                "quantity": quantity
            })
    st.success("Inventory loaded from file.")


# ---------------------------------------------------------
# UI
# ---------------------------------------------------------
st.title("Inventory Management System")

menu = st.sidebar.radio(
    "Please choose an option:",
    (
        "1. Add a product",
        "2. Remove a product",
        "3. Find a product",
        "4. Update a product",
        "5. View all products",
        "6. Save inventory to file",
        "7. Load Inventory from file",
    )
)

st.divider()

if menu == "1. Add a product":
    st.subheader("Add a product")
    with st.form("add_form"):
        id_input = st.number_input("Enter ID", step=1, format="%d")
        name_input = st.text_input("Enter product name")
        category_input = st.text_input("Enter product category")
        price_input = st.number_input("Enter product price ($)", min_value=0.0, format="%.2f")
        quantity_input = st.number_input("Enter product quantity", step=1, format="%d")
        submitted = st.form_submit_button("Add Product")
        if submitted:
            add_product(int(id_input), name_input, category_input, float(price_input), int(quantity_input))

elif menu == "2. Remove a product":
    st.subheader("Remove a product")
    with st.form("remove_form"):
        id_input = st.number_input("Enter product id", step=1, format="%d")
        submitted = st.form_submit_button("Remove Product")
        if submitted:
            remove_product(int(id_input))

elif menu == "3. Find a product":
    st.subheader("Find a product")
    with st.form("find_form"):
        id_input = st.number_input("Enter product id", step=1, format="%d")
        submitted = st.form_submit_button("Find Product")
        if submitted:
            product = find_product(int(id_input))
            if product:
                st.write(f"**Name:** {product['name']}")
                st.write(f"**Category:** {product['category']}")
                st.write(f"**Price:** $ {product['price']}")
                st.write(f"**Quantity:** {product['quantity']}")
            else:
                st.error("Product not found.")

elif menu == "4. Update a product":
    st.subheader("Update a product")
    with st.form("update_form"):
        id_input = st.number_input("Enter the product id", step=1, format="%d")
        name_input = st.text_input("Enter new product name")
        category_input = st.text_input("Enter new product category")
        price_input = st.number_input("Enter new product price ($)", min_value=0.0, format="%.2f")
        quantity_input = st.number_input("Enter new product quantity", step=1, format="%d")
        submitted = st.form_submit_button("Update Product")
        if submitted:
            update_product(int(id_input), name_input, category_input, float(price_input), int(quantity_input))

elif menu == "5. View all products":
    st.subheader("All products")
    if not st.session_state.products:
        st.write("No products in inventory.")
    else:
        for p in st.session_state.products:
            st.write(f"**ID:** {p['id']}")
            st.write(f"**Name:** {p['name']}")
            st.write(f"**Category:** {p['category']}")
            st.write(f"**Price:** $ {p['price']}")
            st.write(f"**Quantity:** {p['quantity']}")
            st.markdown("---")

elif menu == "6. Save inventory to file":
    st.subheader("Save inventory to file")
    if st.button("Save Inventory"):
        save_inventory_to_file("inventory.csv")

elif menu == "7. Load Inventory from file":
    st.subheader("Load Inventory from file")
    if st.button("Load Inventory"):
        load_inventory_from_file("inventory.csv")