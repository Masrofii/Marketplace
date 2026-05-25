-- Marketplace v3 Schema
-- Run this file once on your TiDB / MySQL database to create all tables.
-- If the DB + tables already exist, the IF NOT EXISTS guards make this safe to re-run.

CREATE DATABASE IF NOT EXISTS marketplace;
USE marketplace;

CREATE TABLE IF NOT EXISTS users (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    username   VARCHAR(80)  NOT NULL,
    email      VARCHAR(120) NOT NULL UNIQUE,
    password   VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS items (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    title       VARCHAR(120) NOT NULL,
    description TEXT,
    price       DECIMAL(10,2) NOT NULL,
    category    VARCHAR(50) DEFAULT 'Other',
    image_url   VARCHAR(500),
    sold        TINYINT(1) DEFAULT 0,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Order status values: 'pending' | 'accepted' | 'rejected' | 'completed'
CREATE TABLE IF NOT EXISTS orders (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    item_id    INT NOT NULL,
    buyer_id   INT NOT NULL,
    seller_id  INT NOT NULL,
    status     VARCHAR(20) NOT NULL DEFAULT 'pending',
    message    TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (item_id)   REFERENCES items(id),
    FOREIGN KEY (buyer_id)  REFERENCES users(id),
    FOREIGN KEY (seller_id) REFERENCES users(id)
);
