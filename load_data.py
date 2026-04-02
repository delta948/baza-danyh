# Load Data Script
# This script loads sample data into the database using Python

import mysql.connector
import sqlite3
import psycopg2
from connection_examples import DatabaseManager, connect_mysql, connect_sqlite, connect_postgresql

def load_sample_data_mysql():
    """Load sample data into MySQL database"""
    try:
        # Connect to MySQL
        conn = connect_mysql(password='your_password')  # Replace with your password
        db = DatabaseManager(conn)
        
        print("Loading sample data into MySQL...")
        
        # Insert categories
        categories = [
            ('Electronics', 'Electronic devices and accessories'),
            ('Clothing', 'Apparel and fashion items'),
            ('Books', 'Books and educational materials'),
            ('Home & Garden', 'Home improvement and garden supplies'),
            ('Sports', 'Sports equipment and accessories')
        ]
        
        for cat in categories:
            db.execute_update("INSERT INTO categories (name, description) VALUES (%s, %s)", cat)
        
        print("Categories inserted")
        
        # Insert users
        users = [
            ('john_doe', 'john@example.com', 'hashed_password_1', 'John', 'Doe'),
            ('jane_smith', 'jane@example.com', 'hashed_password_2', 'Jane', 'Smith'),
            ('bob_wilson', 'bob@example.com', 'hashed_password_3', 'Bob', 'Wilson'),
            ('alice_brown', 'alice@example.com', 'hashed_password_4', 'Alice', 'Brown'),
            ('charlie_davis', 'charlie@example.com', 'hashed_password_5', 'Charlie', 'Davis')
        ]
        
        for user in users:
            db.execute_update("INSERT INTO users (username, email, password_hash, first_name, last_name) VALUES (%s, %s, %s, %s, %s)", user)
        
        print("Users inserted")
        
        # Insert products
        products = [
            ('Laptop Pro 15', 'High-performance laptop with 16GB RAM and 512GB SSD', 1299.99, 25, 1),
            ('Wireless Mouse', 'Ergonomic wireless mouse with long battery life', 29.99, 100, 1),
            ('Cotton T-Shirt', 'Comfortable 100% cotton t-shirt', 19.99, 150, 2),
            ('Jeans Classic', 'Classic fit denim jeans', 49.99, 80, 2),
            ('SQL Guide Book', 'Comprehensive guide to SQL programming', 34.99, 45, 3),
            ('Garden Tool Set', 'Complete set of essential garden tools', 89.99, 30, 4),
            ('Yoga Mat', 'Non-slip exercise yoga mat', 24.99, 60, 5),
            ('Running Shoes', 'Professional running shoes with cushioning', 79.99, 40, 5),
            ('Smartphone X', 'Latest smartphone with advanced features', 899.99, 35, 1),
            ('Winter Jacket', 'Warm winter jacket with hood', 89.99, 25, 2)
        ]
        
        for product in products:
            db.execute_update("INSERT INTO products (name, description, price, stock_quantity, category_id) VALUES (%s, %s, %s, %s, %s)", product)
        
        print("Products inserted")
        
        # Insert orders
        orders = [
            (1, 1329.98, 'delivered', '123 Main St, City, State 12345'),
            (2, 69.98, 'processing', '456 Oak Ave, Town, State 67890'),
            (3, 114.97, 'shipped', '789 Pine Rd, Village, State 11223'),
            (1, 54.98, 'pending', '123 Main St, City, State 12345'),
            (4, 979.97, 'delivered', '321 Elm St, City, State 54321')
        ]
        
        for order in orders:
            db.execute_update("INSERT INTO orders (user_id, total_amount, status, shipping_address) VALUES (%s, %s, %s, %s)", order)
        
        print("Orders inserted")
        
        # Insert order items
        order_items = [
            (1, 1, 1, 1299.99),
            (1, 2, 1, 29.99),
            (2, 3, 2, 19.99),
            (2, 4, 1, 29.99),
            (3, 5, 1, 34.99),
            (3, 6, 1, 89.99),
            (4, 7, 1, 24.99),
            (4, 8, 1, 29.99),
            (5, 9, 1, 899.99),
            (5, 10, 1, 79.99)
        ]
        
        for item in order_items:
            db.execute_update("INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (%s, %s, %s, %s)", item)
        
        print("Order items inserted")
        
        # Insert reviews
        reviews = [
            (1, 1, 5, 'Excellent laptop! Very fast and reliable.'),
            (2, 1, 4, 'Good mouse, comfortable to use.'),
            (3, 2, 3, 'Decent t-shirt, but sizing runs small.'),
            (5, 3, 5, 'Perfect SQL guide for beginners!'),
            (6, 3, 4, 'Good quality tools, worth the price.'),
            (7, 4, 5, 'Best yoga mat I\'ve ever used!'),
            (9, 4, 3, 'Phone is good but battery life could be better.'),
            (1, 5, 4, 'Great performance, but a bit expensive.'),
            (10, 2, 5, 'Very warm and comfortable jacket!'),
            (8, 5, 4, 'Good running shoes, great for daily exercise.')
        ]
        
        for review in reviews:
            db.execute_update("INSERT INTO reviews (product_id, user_id, rating, comment) VALUES (%s, %s, %s, %s)", review)
        
        print("Reviews inserted")
        
        print("\nAll sample data loaded successfully into MySQL!")
        
        # Show statistics
        stats = db.execute_query("""
            SELECT 
                (SELECT COUNT(*) FROM users) as users,
                (SELECT COUNT(*) FROM categories) as categories,
                (SELECT COUNT(*) FROM products) as products,
                (SELECT COUNT(*) FROM orders) as orders,
                (SELECT COUNT(*) FROM reviews) as reviews
        """)
        
        print("\nDatabase Statistics:")
        for key, value in stats[0].items():
            print(f"   {key.capitalize()}: {value}")
        
        db.close()
        
    except Exception as e:
        print("Error loading data into MySQL: {e}")

def load_sample_data_sqlite():
    """Load sample data into SQLite database"""
    try:
        conn = connect_sqlite('database.db')
        db = DatabaseManager(conn)
        
        print("Loading sample data into SQLite...")
        
        # Create tables first (SQLite version)
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                first_name TEXT,
                last_name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                price REAL NOT NULL,
                stock_quantity INTEGER DEFAULT 0,
                category_id INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
            )
        """)
        
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                total_amount REAL NOT NULL,
                status TEXT DEFAULT 'pending',
                order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                shipping_address TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                unit_price REAL NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
                FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
            )
        """)
        
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                rating INTEGER CHECK (rating >= 1 AND rating <= 5),
                comment TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                UNIQUE (product_id, user_id)
            )
        """)
        
        print("Tables created")
        
        # Insert data (using ? for SQLite)
        categories = [
            ('Electronics', 'Electronic devices and accessories'),
            ('Clothing', 'Apparel and fashion items'),
            ('Books', 'Books and educational materials'),
            ('Home & Garden', 'Home improvement and garden supplies'),
            ('Sports', 'Sports equipment and accessories')
        ]
        
        for cat in categories:
            db.execute_update("INSERT INTO categories (name, description) VALUES (?, ?)", cat)
        
        print("Categories inserted")
        
        users = [
            ('john_doe', 'john@example.com', 'hashed_password_1', 'John', 'Doe'),
            ('jane_smith', 'jane@example.com', 'hashed_password_2', 'Jane', 'Smith'),
            ('bob_wilson', 'bob@example.com', 'hashed_password_3', 'Bob', 'Wilson'),
            ('alice_brown', 'alice@example.com', 'hashed_password_4', 'Alice', 'Brown'),
            ('charlie_davis', 'charlie@example.com', 'hashed_password_5', 'Charlie', 'Davis')
        ]
        
        for user in users:
            db.execute_update("INSERT INTO users (username, email, password_hash, first_name, last_name) VALUES (?, ?, ?, ?, ?)", user)
        
        print("Users inserted")
        
        products = [
            ('Laptop Pro 15', 'High-performance laptop with 16GB RAM and 512GB SSD', 1299.99, 25, 1),
            ('Wireless Mouse', 'Ergonomic wireless mouse with long battery life', 29.99, 100, 1),
            ('Cotton T-Shirt', 'Comfortable 100% cotton t-shirt', 19.99, 150, 2),
            ('Jeans Classic', 'Classic fit denim jeans', 49.99, 80, 2),
            ('SQL Guide Book', 'Comprehensive guide to SQL programming', 34.99, 45, 3),
            ('Garden Tool Set', 'Complete set of essential garden tools', 89.99, 30, 4),
            ('Yoga Mat', 'Non-slip exercise yoga mat', 24.99, 60, 5),
            ('Running Shoes', 'Professional running shoes with cushioning', 79.99, 40, 5),
            ('Smartphone X', 'Latest smartphone with advanced features', 899.99, 35, 1),
            ('Winter Jacket', 'Warm winter jacket with hood', 89.99, 25, 2)
        ]
        
        for product in products:
            db.execute_update("INSERT INTO products (name, description, price, stock_quantity, category_id) VALUES (?, ?, ?, ?, ?)", product)
        
        print("Products inserted")

        # Insert orders
        orders = [
            (1, 1329.98, 'delivered', '123 Main St, City, State 12345'),
            (2, 69.98, 'processing', '456 Oak Ave, Town, State 67890'),
            (3, 114.97, 'shipped', '789 Pine Rd, Village, State 11223'),
            (1, 54.98, 'pending', '123 Main St, City, State 12345'),
            (4, 979.97, 'delivered', '321 Elm St, City, State 54321')
        ]
        
        for order in orders:
            db.execute_update("INSERT INTO orders (user_id, total_amount, status, shipping_address) VALUES (?, ?, ?, ?)", order)
        
        print("Orders inserted")
        
        # Insert order items
        order_items = [
            (1, 1, 1, 1299.99),
            (1, 2, 1, 29.99),
            (2, 3, 2, 19.99),
            (2, 4, 1, 29.99),
            (3, 5, 1, 34.99),
            (3, 6, 1, 89.99),
            (4, 7, 1, 24.99),
            (4, 8, 1, 29.99),
            (5, 9, 1, 899.99),
            (5, 10, 1, 79.99)
        ]
        
        for item in order_items:
            db.execute_update("INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (?, ?, ?, ?)", item)
        
        print("Order items inserted")
        
        # Insert reviews
        reviews = [
            (1, 1, 5, 'Excellent laptop! Very fast and reliable.'),
            (2, 1, 4, 'Good mouse, comfortable to use.'),
            (3, 2, 3, 'Decent t-shirt, but sizing runs small.'),
            (5, 3, 5, 'Perfect SQL guide for beginners!'),
            (6, 3, 4, 'Good quality tools, worth the price.'),
            (7, 4, 5, 'Best yoga mat I\'ve ever used!'),
            (9, 4, 3, 'Phone is good but battery life could be better.'),
            (1, 5, 4, 'Great performance, but a bit expensive.'),
            (10, 2, 5, 'Very warm and comfortable jacket!'),
            (8, 5, 4, 'Good running shoes, great for daily exercise.')
        ]
        
        for review in reviews:
            db.execute_update("INSERT INTO reviews (product_id, user_id, rating, comment) VALUES (?, ?, ?, ?)", review)
        
        print("Reviews inserted")
        
        print("\nSample data loaded successfully into SQLite!")
        
        # Show statistics
        stats = db.execute_query("""
            SELECT 
                (SELECT COUNT(*) FROM users) as users,
                (SELECT COUNT(*) FROM categories) as categories,
                (SELECT COUNT(*) FROM products) as products,
                (SELECT COUNT(*) FROM orders) as orders,
                (SELECT COUNT(*) FROM reviews) as reviews
        """)
        
        print("\nDatabase Statistics:")
        for key, value in stats[0].items():
            print(f"   {key.capitalize()}: {value}")
        
        db.close()
        
    except Exception as e:
        print("Error loading data into SQLite: {}".format(e))

if __name__ == "__main__":
    print("Choose database type:")
    print("1. MySQL")
    print("2. SQLite")
    
    choice = input("Enter your choice (1 or 2): ")
    
    if choice == "1":
        load_sample_data_mysql()
    elif choice == "2":
        load_sample_data_sqlite()
    else:
        print("Invalid choice. Please enter 1 or 2.")
