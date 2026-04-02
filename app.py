from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/users')
def users():
    conn = get_db_connection()
    users = conn.execute('SELECT * FROM users ORDER BY id').fetchall()
    conn.close()
    return render_template('users.html', users=users)

@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories ORDER BY id').fetchall()
    conn.close()
    return render_template('categories.html', categories=categories)

@app.route('/products')
def products():
    conn = get_db_connection()
    products = conn.execute('''
        SELECT p.*, c.name as category_name 
        FROM products p 
        LEFT JOIN categories c ON p.category_id = c.id 
        ORDER BY p.id
    ''').fetchall()
    conn.close()
    return render_template('products.html', products=products)

@app.route('/orders')
def orders():
    conn = get_db_connection()
    orders = conn.execute('''
        SELECT o.*, u.username 
        FROM orders o 
        JOIN users u ON o.user_id = u.id 
        ORDER BY o.id
    ''').fetchall()
    conn.close()
    return render_template('orders.html', orders=orders)

@app.route('/reviews')
def reviews():
    conn = get_db_connection()
    reviews = conn.execute('''
        SELECT r.*, p.name as product_name, u.username 
        FROM reviews r 
        JOIN products p ON r.product_id = p.id 
        JOIN users u ON r.user_id = u.id 
        ORDER BY r.id
    ''').fetchall()
    conn.close()
    return render_template('reviews.html', reviews=reviews)

@app.route('/api/stats')
def api_stats():
    conn = get_db_connection()
    stats = {
        'users': conn.execute('SELECT COUNT(*) FROM users').fetchone()[0],
        'categories': conn.execute('SELECT COUNT(*) FROM categories').fetchone()[0],
        'products': conn.execute('SELECT COUNT(*) FROM products').fetchone()[0],
        'orders': conn.execute('SELECT COUNT(*) FROM orders').fetchone()[0],
        'reviews': conn.execute('SELECT COUNT(*) FROM reviews').fetchone()[0]
    }
    conn.close()
    return jsonify(stats)

@app.route('/admin')
def admin():
    return render_template('admin.html')

# --- ADMIN API ROUTES ---

@app.route('/api/admin/stats')
def api_admin_stats():
    conn = get_db_connection()
    stats = {
        'total_revenue': conn.execute('SELECT SUM(total_amount) FROM orders WHERE status != "cancelled"').fetchone()[0] or 0,
        'active_orders': conn.execute('SELECT COUNT(*) FROM orders WHERE status IN ("pending", "processing", "shipped")').fetchone()[0],
        'total_stock': conn.execute('SELECT SUM(stock_quantity) FROM products').fetchone()[0] or 0,
        'avg_rating': conn.execute('SELECT AVG(rating) FROM reviews').fetchone()[0] or 0
    }
    conn.close()
    return jsonify(stats)

@app.route('/api/admin/categories')
def api_admin_categories():
    conn = get_db_connection()
    categories = conn.execute('''
        SELECT c.*, COUNT(p.id) as product_count 
        FROM categories c 
        LEFT JOIN products p ON c.id = p.category_id 
        GROUP BY c.id 
        ORDER BY c.id
    ''').fetchall()
    conn.close()
    return jsonify([dict(cat) for cat in categories])

@app.route('/api/admin/add_category', methods=['POST'])
def api_admin_add_category():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Название обязательно'}), 400
    conn = get_db_connection()
    conn.execute('INSERT INTO categories (name, description) VALUES (?, ?)', 
                (data['name'], data.get('description', '')))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/admin/update_category', methods=['POST'])
def api_admin_update_category():
    data = request.get_json()
    if not data or 'id' not in data or 'name' not in data:
        return jsonify({'error': 'ID и Название обязательны'}), 400
    conn = get_db_connection()
    conn.execute('UPDATE categories SET name = ?, description = ? WHERE id = ?', 
                (data['name'], data.get('description', ''), data['id']))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/admin/delete_category/<int:category_id>', methods=['DELETE'])
def api_admin_delete_category(category_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM categories WHERE id = ?', (category_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/admin/delete_product/<int:product_id>', methods=['DELETE'])
def api_admin_delete_product(product_id):
    conn = get_db_connection()
    try:
        conn.execute('DELETE FROM products WHERE id = ?', (product_id,))
        conn.commit()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    finally:
        conn.close()

@app.route('/api/admin/orders')
def api_admin_orders():
    conn = get_db_connection()
    orders = conn.execute('''
        SELECT o.*, u.username 
        FROM orders o 
        JOIN users u ON o.user_id = u.id 
        ORDER BY o.id DESC
    ''').fetchall()
    conn.close()
    return jsonify([dict(order) for order in orders])

@app.route('/api/admin/update_order_status', methods=['POST'])
def api_admin_update_order_status():
    data = request.get_json()
    if not data or 'id' not in data or 'status' not in data:
        return jsonify({'error': 'ID and Status are required'}), 400
    conn = get_db_connection()
    conn.execute('UPDATE orders SET status = ? WHERE id = ?', (data['status'], data['id']))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/admin/users')
def api_admin_users():
    conn = get_db_connection()
    users = conn.execute('''
        SELECT u.*, COUNT(o.id) as order_count 
        FROM users u 
        LEFT JOIN orders o ON u.id = o.user_id 
        GROUP BY u.id 
        ORDER BY u.id
    ''').fetchall()
    conn.close()
    return jsonify([dict(user) for user in users])

@app.route('/api/admin/delete_user/<int:user_id>', methods=['DELETE'])
def api_admin_delete_user(user_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/admin/products')
def api_admin_products():
    conn = get_db_connection()
    products = conn.execute('''
        SELECT p.*, c.name as category_name 
        FROM products p 
        LEFT JOIN categories c ON p.category_id = c.id 
        ORDER BY p.id
    ''').fetchall()
    conn.close()
    return jsonify([dict(product) for product in products])

@app.route('/api/add_user', methods=['POST'])
def add_user():
    data = request.get_json()
    required = ['username', 'email', 'password', 'first_name', 'last_name']
    if not data or not all(k in data for k in required):
        return jsonify({'error': 'Не все поля заполнены. Обязательны: ' + ', '.join(required)}), 400
    
    password_hash = generate_password_hash(data['password'])
    conn = get_db_connection()
    try:
        conn.execute('''
            INSERT INTO users (username, email, password_hash, first_name, last_name) 
            VALUES (?, ?, ?, ?, ?)
        ''', (data['username'], data['email'], password_hash, data['first_name'], data['last_name']))
        conn.commit()
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Пользователь с таким именем или email уже существует'}), 400
    finally:
        conn.close()
    return jsonify({'success': True})

@app.route('/api/add_product', methods=['POST'])
def add_product():
    data = request.get_json()
    required = ['name', 'price', 'stock_quantity', 'category_id']
    if not data or not all(k in data for k in required):
        return jsonify({'error': 'Не заполнены обязательные поля'}), 400
        
    conn = get_db_connection()
    conn.execute('''
        INSERT INTO products (name, description, price, stock_quantity, category_id) 
        VALUES (?, ?, ?, ?, ?)
    ''', (data['name'], data.get('description', ''), float(data['price']), 
          int(data['stock_quantity']), int(data['category_id'])))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
