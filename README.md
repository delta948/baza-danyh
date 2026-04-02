# SQL Database Project

A complete SQL database setup with schema, sample data, and connection examples for a basic e-commerce application.

## 📁 Project Structure

```
baz_danyh/
├── schema.sql              # Database schema and table definitions
├── sample_data.sql         # Sample data for testing
├── connection_examples.py  # Python connection examples
└── README.md              # This file
```

## 🗄️ Database Schema

The database includes the following tables:

- **users** - User accounts and profiles
- **categories** - Product categories
- **products** - Product catalog
- **orders** - Customer orders
- **order_items** - Individual items within orders
- **reviews** - Product reviews by users

## 🚀 Quick Start

### 1. Choose Your Database System

This project supports multiple database systems:
- **MySQL** (recommended for production)
- **PostgreSQL** (advanced features)
- **SQLite** (development/testing)

### 2. MySQL Setup

```bash
# Install MySQL (if not already installed)
# On Ubuntu/Debian:
sudo apt update && sudo apt install mysql-server

# On Windows: Download from https://dev.mysql.com/downloads/mysql/
# On macOS: brew install mysql
```

```bash
# Start MySQL service
sudo systemctl start mysql  # Linux
brew services start mysql   # macOS
```

```sql
-- Create database and user
mysql -u root -p

CREATE DATABASE myapp;
CREATE USER 'app_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON myapp.* TO 'app_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

```bash
# Import schema and data
mysql -u app_user -p myapp < schema.sql
mysql -u app_user -p myapp < sample_data.sql
```

### 3. PostgreSQL Setup

```bash
# Install PostgreSQL
sudo apt install postgresql postgresql-contrib  # Ubuntu/Debian
brew install postgresql                          # macOS
```

```bash
# Create database and user
sudo -u postgres psql

CREATE DATABASE myapp;
CREATE USER app_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE myapp TO app_user;
\q
```

```bash
# Import schema (may need minor adjustments for PostgreSQL syntax)
psql -U app_user -d myapp -f schema.sql
psql -U app_user -d myapp -f sample_data.sql
```

### 4. SQLite Setup (Easiest)

```bash
# No installation needed - SQLite is built-in
# Just run the Python example to create the database
python connection_examples.py
```

## 🐍 Python Integration

Install required packages:

```bash
pip install mysql-connector-python psycopg2-binary
```

Update connection details in `connection_examples.py`:

```python
# MySQL
connection = connect_mysql(
    host='localhost',
    database='myapp',
    user='app_user',
    password='your_password'
)

# PostgreSQL
connection = connect_postgresql(
    host='localhost',
    database='myapp',
    user='app_user',
    password='your_password'
)
```

## 📊 Sample Queries

```sql
-- Get all users with their orders
SELECT u.username, u.email, COUNT(o.id) as order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id;

-- Get products with average rating
SELECT p.name, p.price, AVG(r.rating) as avg_rating
FROM products p
LEFT JOIN reviews r ON p.id = r.product_id
GROUP BY p.id;

-- Get total sales by category
SELECT c.name, SUM(oi.quantity * oi.unit_price) as total_sales
FROM categories c
JOIN products p ON c.id = p.category_id
JOIN order_items oi ON p.id = oi.product_id
GROUP BY c.id;
```

## 🔧 Database Management

### Backup Database

```bash
# MySQL
mysqldump -u app_user -p myapp > backup.sql

# PostgreSQL
pg_dump -U app_user myapp > backup.sql

# SQLite (just copy the .db file)
cp database.db backup.db
```

### Restore Database

```bash
# MySQL
mysql -u app_user -p myapp < backup.sql

# PostgreSQL
psql -U app_user -d myapp -f backup.sql
```

## 🛠️ Development Tips

1. **Use transactions** for data integrity
2. **Add indexes** for frequently queried columns
3. **Normalize** data to avoid redundancy
4. **Use foreign keys** to maintain referential integrity
5. **Regular backups** are essential

## 📝 Schema Details

### Users Table
- Stores user authentication and profile information
- Includes timestamps for creation and updates

### Products Table
- Product catalog with pricing and inventory
- Linked to categories for organization

### Orders Table
- Customer orders with status tracking
- Includes shipping information

### Reviews Table
- User ratings and comments for products
- One review per user per product

## 🔒 Security Considerations

1. **Never commit passwords** to version control
2. **Use parameterized queries** to prevent SQL injection
3. **Limit database user permissions** to what's needed
4. **Regularly update** database software
5. **Use SSL** for database connections in production

## 📞 Support

For issues or questions:
1. Check database logs for errors
2. Verify connection parameters
3. Ensure database server is running
4. Test with simple queries first
