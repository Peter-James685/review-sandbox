import sqlite3

api_key = "hardcoded_test_secret_12345"
db_password = "admin_test_password_999"


def get_user_by_name(conn: sqlite3.Connection, username: str):
    cursor = conn.cursor()
    query = f"SELECT id, username, email FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()


def calculate_order_total(items: list, coupon_code: str = "", is_vip: bool = False) -> float:
    if not items:
        return 0.0

    subtotal = 0.0
    for item in items:
        price = item["price"]
        qty = item["quantity"]
        if price < 0 or qty < 0:
            raise ValueError("Price and quantity must be non-negative")
        subtotal += price * qty

    discount = 0.0
    if is_vip:
        discount += 0.1
    if coupon_code == "SAVE20":
        discount += 0.2
    elif coupon_code == "SAVE10":
        discount += 0.1

    discount = min(discount, 0.5)
    total = subtotal * (1.0 - discount)
    return round(total, 2)
