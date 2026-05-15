from database import connect

# ------------------ ADD PRODUCT ------------------
def add_product(name, price, stock):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO products (name, price, stock)
    VALUES (?, ?, ?)
    """, (name, price, stock))

    conn.commit()
    conn.close()


# ------------------ GET PRODUCTS ------------------
def get_products():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    conn.close()
    return data


# ------------------ UPDATE STOCK ------------------
def update_stock(product_id, new_stock):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE products
    SET stock = ?
    WHERE id = ?
    """, (new_stock, product_id))

    conn.commit()
    conn.close()


# ------------------ UPDATE PRODUCT (NEW) ------------------
def update_product(product_id, price, stock):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE products
    SET price = ?, stock = ?
    WHERE id = ?
    """, (price, stock, product_id))

    conn.commit()
    conn.close()


# ------------------ DELETE PRODUCT ------------------
def delete_product(product_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))

    conn.commit()
    conn.close()


# ------------------ CREATE ORDER ------------------
def create_order(product_id, quantity):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT price, stock FROM products WHERE id = ?", (product_id,))
    result = cursor.fetchone()

    if not result:
        return "❌ Product not found"

    price, stock = result

    if quantity > stock:
        return "❌ Not enough stock"

    total_price = price * quantity

    cursor.execute("""
    INSERT INTO orders (product_id, quantity, total_price)
    VALUES (?, ?, ?)
    """, (product_id, quantity, total_price))

    cursor.execute("""
    UPDATE products
    SET stock = stock - ?
    WHERE id = ?
    """, (quantity, product_id))

    conn.commit()
    conn.close()

    return f"✅ Order placed! Total: ₹{total_price}"


# ------------------ GET ORDERS (FOR UI) ------------------
def get_orders():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT p.name, o.quantity, o.total_price, o.date
    FROM orders o
    JOIN products p ON o.product_id = p.id
    ORDER BY o.date DESC
    """)

    data = cursor.fetchall()
    conn.close()
    return data


# ------------------ TOTAL SALES ------------------
def total_sales():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(total_price) FROM orders")
    result = cursor.fetchone()

    conn.close()

    return result[0] if result[0] else 0


# ------------------ TOP PRODUCTS ------------------
def get_top_products():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT p.name, SUM(o.quantity) as total_sold
    FROM orders o
    JOIN products p ON o.product_id = p.id
    GROUP BY p.name
    ORDER BY total_sold DESC
    LIMIT 5
    """)

    data = cursor.fetchall()
    conn.close()
    return data