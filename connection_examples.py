# Database Connection Examples
# This file contains examples of how to connect to the SQL database

import mysql.connector
import sqlite3
import psycopg2
from typing import Optional, Dict, Any, List

# MySQL Connection Example
def connect_mysql(host: str = 'localhost', database: str = 'myapp', 
                 user: str = 'root', password: str = '') -> mysql.connector.MySQLConnection:
    """Connect to MySQL database"""
    try:
        connection = mysql.connector.connect(
            host=host,
            database=database,
            user=user,
            password=password
        )
        print("MySQL connection successful")
        return connection
    except mysql.connector.Error as err:
        print(f"Error connecting to MySQL: {err}")
        raise

# SQLite Connection Example
def connect_sqlite(db_file: str = 'database.db') -> sqlite3.Connection:
    """Connect to SQLite database"""
    try:
        connection = sqlite3.connect(db_file)
        print("SQLite connection successful")
        return connection
    except sqlite3.Error as err:
        print(f"Error connecting to SQLite: {err}")
        raise

# PostgreSQL Connection Example
def connect_postgresql(host: str = 'localhost', database: str = 'myapp',
                      user: str = 'postgres', password: str = '') -> psycopg2.extensions.connection:
    """Connect to PostgreSQL database"""
    try:
        connection = psycopg2.connect(
            host=host,
            database=database,
            user=user,
            password=password
        )
        print("PostgreSQL connection successful")
        return connection
    except psycopg2.Error as err:
        print(f"Error connecting to PostgreSQL: {err}")
        raise

# Database Operations Class
class DatabaseManager:
    def __init__(self, connection):
        self.connection = connection
        self.cursor = connection.cursor()
    
    def execute_query(self, query: str, params: Optional[tuple] = None) -> List[Dict[str, Any]]:
        """Execute a SELECT query and return results"""
        try:
            self.cursor.execute(query, params or ())
            columns = [desc[0] for desc in self.cursor.description]
            results = [dict(zip(columns, row)) for row in self.cursor.fetchall()]
            return results
        except Exception as err:
            print(f"Error executing query: {err}")
            raise
    
    def execute_update(self, query: str, params: Optional[tuple] = None) -> int:
        """Execute an INSERT/UPDATE/DELETE query"""
        try:
            self.cursor.execute(query, params or ())
            self.connection.commit()
            return self.cursor.rowcount
        except Exception as err:
            print(f"Error executing update: {err}")
            self.connection.rollback()
            raise
    
    def close(self):
        """Close database connection"""
        self.cursor.close()
        self.connection.close()

# Example Usage Functions
def example_queries():
    """Example database queries"""
    
    # MySQL Example
    try:
        mysql_conn = connect_mysql(password='your_password')
        db = DatabaseManager(mysql_conn)
        
        # Get all users
        users = db.execute_query("SELECT * FROM users")
        print("Users:", users)
        
        # Get products with categories
        products = db.execute_query("""
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category_id = c.id
        """)
        print("Products:", products)
        
        # Get user orders
        orders = db.execute_query("""
            SELECT o.*, u.username 
            FROM orders o 
            JOIN users u ON o.user_id = u.id
        """)
        print("Orders:", orders)
        
        db.close()
        
    except Exception as e:
        print(f"MySQL example failed: {e}")
    
    # SQLite Example
    try:
        sqlite_conn = connect_sqlite('example.db')
        db = DatabaseManager(sqlite_conn)
        
        # Create table (SQLite version)
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS test_table (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Insert data
        db.execute_update("INSERT INTO test_table (name) VALUES (?)", ("Test Item",))
        
        # Query data
        results = db.execute_query("SELECT * FROM test_table")
        print("SQLite results:", results)
        
        db.close()
        
    except Exception as e:
        print(f"SQLite example failed: {e}")

if __name__ == "__main__":
    example_queries()
