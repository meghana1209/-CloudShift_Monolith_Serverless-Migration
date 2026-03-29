CREATE DATABASE IF NOT EXISTS cloudshift;
USE cloudshift;

CREATE TABLE IF NOT EXISTS products (
    id    INT AUTO_INCREMENT PRIMARY KEY,
    name  VARCHAR(255) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    stock INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample data
INSERT INTO products (name, price, stock) VALUES
    ('Laptop',     999.99, 50),
    ('Mouse',       29.99, 200),
    ('Keyboard',    49.99, 150),
    ('Monitor',    299.99, 75),
    ('USB Hub',     19.99, 300);
