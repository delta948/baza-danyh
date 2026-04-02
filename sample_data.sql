-- Sample Data Insertion Script
-- This script populates the database with sample data for testing

-- Insert categories
INSERT INTO categories (name, description) VALUES
('Electronics', 'Electronic devices and accessories'),
('Clothing', 'Apparel and fashion items'),
('Books', 'Books and educational materials'),
('Home & Garden', 'Home improvement and garden supplies'),
('Sports', 'Sports equipment and accessories');

-- Insert users
INSERT INTO users (username, email, password_hash, first_name, last_name) VALUES
('john_doe', 'john@example.com', 'hashed_password_1', 'John', 'Doe'),
('jane_smith', 'jane@example.com', 'hashed_password_2', 'Jane', 'Smith'),
('bob_wilson', 'bob@example.com', 'hashed_password_3', 'Bob', 'Wilson'),
('alice_brown', 'alice@example.com', 'hashed_password_4', 'Alice', 'Brown'),
('charlie_davis', 'charlie@example.com', 'hashed_password_5', 'Charlie', 'Davis');

-- Insert products
INSERT INTO products (name, description, price, stock_quantity, category_id) VALUES
('Laptop Pro 15', 'High-performance laptop with 16GB RAM and 512GB SSD', 1299.99, 25, 1),
('Wireless Mouse', 'Ergonomic wireless mouse with long battery life', 29.99, 100, 1),
('Cotton T-Shirt', 'Comfortable 100% cotton t-shirt', 19.99, 150, 2),
('Jeans Classic', 'Classic fit denim jeans', 49.99, 80, 2),
('SQL Guide Book', 'Comprehensive guide to SQL programming', 34.99, 45, 3),
('Garden Tool Set', 'Complete set of essential garden tools', 89.99, 30, 4),
('Yoga Mat', 'Non-slip exercise yoga mat', 24.99, 60, 5),
('Running Shoes', 'Professional running shoes with cushioning', 79.99, 40, 5),
('Smartphone X', 'Latest smartphone with advanced features', 899.99, 35, 1),
('Winter Jacket', 'Warm winter jacket with hood', 89.99, 25, 2);

-- Insert orders
INSERT INTO orders (user_id, total_amount, status, shipping_address) VALUES
(1, 1329.98, 'delivered', '123 Main St, City, State 12345'),
(2, 69.98, 'processing', '456 Oak Ave, Town, State 67890'),
(3, 114.97, 'shipped', '789 Pine Rd, Village, State 11223'),
(1, 54.98, 'pending', '123 Main St, City, State 12345'),
(4, 979.97, 'delivered', '321 Elm St, City, State 54321');

-- Insert order items
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 1299.99),
(1, 2, 1, 29.99),
(2, 3, 2, 19.99),
(2, 4, 1, 29.99),
(3, 5, 1, 34.99),
(3, 6, 1, 89.99),
(4, 7, 1, 24.99),
(4, 8, 1, 29.99),
(5, 9, 1, 899.99),
(5, 10, 1, 79.99);

-- Insert reviews
INSERT INTO reviews (product_id, user_id, rating, comment) VALUES
(1, 1, 5, 'Excellent laptop! Very fast and reliable.'),
(2, 1, 4, 'Good mouse, comfortable to use.'),
(3, 2, 3, 'Decent t-shirt, but sizing runs small.'),
(5, 3, 5, 'Perfect SQL guide for beginners!'),
(6, 3, 4, 'Good quality tools, worth the price.'),
(7, 4, 5, 'Best yoga mat I''ve ever used!'),
(9, 4, 3, 'Phone is good but battery life could be better.'),
(1, 5, 4, 'Great performance, but a bit expensive.'),
(10, 2, 5, 'Very warm and comfortable jacket!'),
(8, 5, 4, 'Good running shoes, great for daily exercise.');
