import sqlite3

# Connect to database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Check tables
cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
tables = cursor.fetchall()
print("Tables in database:")
for table in tables:
    print(f"  - {table[0]}")

print("\nData counts:")
cursor.execute('SELECT COUNT(*) FROM users')
print(f"Users: {cursor.fetchone()[0]}")

cursor.execute('SELECT COUNT(*) FROM categories')
print(f"Categories: {cursor.fetchone()[0]}")

cursor.execute('SELECT COUNT(*) FROM products')
print(f"Products: {cursor.fetchone()[0]}")

print("\nSample data:")
cursor.execute('SELECT username, email FROM users LIMIT 3')
users = cursor.fetchall()
print("Users:")
for user in users:
    print(f"  - {user[0]} ({user[1]})")

cursor.execute('SELECT name, price FROM products LIMIT 3')
products = cursor.fetchall()
print("\nProducts:")
for product in products:
    print(f"  - {product[0]} (${product[1]})")

conn.close()
