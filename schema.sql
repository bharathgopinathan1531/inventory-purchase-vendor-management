CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    hashed_password VARCHAR(255),
    role VARCHAR(50)
);

CREATE TABLE vendors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vendor_name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    address TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    is_deleted BOOLEAN DEFAULT FALSE
);

CREATE TABLE purchase_orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vendor_id INTEGER,
    product_name VARCHAR(100),
    quantity INTEGER,
    unit_price REAL,
    total_amount REAL,
    expected_delivery_date DATE,
    status VARCHAR(50),

    FOREIGN KEY (vendor_id)
    REFERENCES vendors(id)
);