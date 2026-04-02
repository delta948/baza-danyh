import sqlite3

def view_all_data():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    print("=" * 60)
    print("DATABASE - FULL OVERVIEW")
    print("=" * 60)
    
    # Users
    print("\nUSERS:")
    cursor.execute('SELECT id, username, email, first_name, last_name FROM users')
    users = cursor.fetchall()
    for user in users:
        print(f"  ID: {user[0]} | {user[1]} ({user[2]}) | {user[3]} {user[4]}")
    
    # Categories
    print("\nCATEGORIES:")
    cursor.execute('SELECT id, name, description FROM categories')
    categories = cursor.fetchall()
    for cat in categories:
        print(f"  ID: {cat[0]} | {cat[1]} - {cat[2]}")
    
    # Products
    print("\nPRODUCTS:")
    cursor.execute('SELECT p.id, p.name, p.price, p.stock_quantity, c.name FROM products p LEFT JOIN categories c ON p.category_id = c.id')
    products = cursor.fetchall()
    for product in products:
        print(f"  ID: {product[0]} | {product[1]} | ${product[2]} | {product[3]} pcs | {product[4]}")
    
    # Orders
    print("\nORDERS:")
    cursor.execute('SELECT o.id, u.username, o.total_amount, o.status, o.order_date FROM orders o JOIN users u ON o.user_id = u.id')
    orders = cursor.fetchall()
    if orders:
        for order in orders:
            print(f"  ID: {order[0]} | User: {order[1]} | Total: ${order[2]} | Status: {order[3]} | Date: {order[4]}")
    else:
        print("  No orders yet")
    
    # Reviews
    print("\nREVIEWS:")
    cursor.execute('SELECT r.id, p.name, u.username, r.rating, r.comment FROM reviews r JOIN products p ON r.product_id = p.id JOIN users u ON r.user_id = u.id')
    reviews = cursor.fetchall()
    if reviews:
        for review in reviews:
            print(f"  ID: {review[0]} | Product: {review[1]} | User: {review[2]} | Rating: {review[3]}/5 | {review[4]}")
    else:
        print("  No reviews yet")
    
    # Statistics
    print("\nSTATISTICS:")
    stats = {
        'Users': cursor.execute('SELECT COUNT(*) FROM users').fetchone()[0],
        'Categories': cursor.execute('SELECT COUNT(*) FROM categories').fetchone()[0],
        'Products': cursor.execute('SELECT COUNT(*) FROM products').fetchone()[0],
        'Orders': cursor.execute('SELECT COUNT(*) FROM orders').fetchone()[0],
        'Reviews': cursor.execute('SELECT COUNT(*) FROM reviews').fetchone()[0]
    }
    
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    print("\n" + "=" * 60)
    print("Database file: database.db")
    print("File size: {:.2f} KB".format(__import__('os').path.getsize('database.db') / 1024))
    print("=" * 60)
    
    conn.close()

if __name__ == "__main__":
    view_all_data()
