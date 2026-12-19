"""
Problem Statement: Build a menu-driven inventory database to add products,
view stock, and record sales without allowing stock to become negative.
Class & Topic: Class 12 | SQL with Python - Inventory Database
Difficulty: Complex
Concepts Used: sqlite3, INSERT, SELECT, UPDATE, CHECK, parameterized queries
"""

import math
import sqlite3

DATABASE = "school_inventory.db"


def create_table(connection):
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            quantity INTEGER NOT NULL CHECK (quantity >= 0),
            price REAL NOT NULL CHECK (price >= 0)
        )
        """
    )


def add_product(connection):
    name = input("Product name: ").strip()
    if not name:
        print("Product name cannot be empty.")
        return
    try:
        quantity = int(input("Quantity: "))
        price = float(input("Price: "))
    except ValueError:
        print("Quantity must be a whole number and price must be numeric.")
        return
    if quantity < 0 or price < 0 or not math.isfinite(price):
        print("Quantity and price must be finite and non-negative.")
        return
    try:
        connection.execute(
            "INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)",
            (name, quantity, price),
        )
        connection.commit()
        print("Product added.")
    except sqlite3.IntegrityError as error:
        print("Could not add product:", error)


def show_products(connection):
    products = connection.execute(
        "SELECT product_id, name, quantity, price FROM products ORDER BY name"
    ).fetchall()
    if not products:
        print("Inventory is empty.")
        return
    for product_id, name, quantity, price in products:
        print(f"{product_id}: {name} | stock {quantity} | ${price:.2f}")


def record_sale(connection):
    try:
        product_id = int(input("Product ID: "))
        quantity_sold = int(input("Quantity sold: "))
    except ValueError:
        print("Product ID and quantity must be whole numbers.")
        return
    if quantity_sold <= 0:
        print("Quantity sold must be greater than zero.")
        return

    cursor = connection.execute(
        "UPDATE products SET quantity = quantity - ? "
        "WHERE product_id = ? AND quantity >= ?",
        (quantity_sold, product_id, quantity_sold),
    )
    connection.commit()
    if cursor.rowcount:
        print("Sale recorded; stock updated.")
    else:
        print("Product not found or there is not enough stock.")


def main():
    with sqlite3.connect(DATABASE) as connection:
        create_table(connection)
        while True:
            print("\n1. Add product  2. Show inventory  3. Record sale  4. Exit")
            choice = input("Choose an option: ").strip()
            if choice == "1":
                add_product(connection)
            elif choice == "2":
                show_products(connection)
            elif choice == "3":
                record_sale(connection)
            elif choice == "4":
                break
            else:
                print("Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
Notebook
30
2.50
2
4

Sample Output:
Product added.
1: Notebook | stock 30 | $2.50
"""
