-- MySQL Schema
CREATE DATABASE xtreme;
USE xtreme;

CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    price DECIMAL(10,2),
    category VARCHAR(30)
);

-- Sample Data
INSERT INTO products VALUES
(101, 'Cricket Bat', 4999.99, 'Cricket'),
(102, 'Football', 1299.50, 'Football');
