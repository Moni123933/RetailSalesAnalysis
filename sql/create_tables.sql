DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS orders;

CREATE TABLE customers (
    CustomerID TEXT PRIMARY KEY,
    CustomerName TEXT NOT NULL,
    City TEXT
);

CREATE TABLE products (
    ProductID TEXT PRIMARY KEY,
    ProductName TEXT NOT NULL,
    Category TEXT,
    Price REAL
);

CREATE TABLE orders (
    OrderID TEXT PRIMARY KEY,
    CustomerID TEXT,
    ProductID TEXT,
    Quantity INTEGER,
    OrderDate TEXT,
    FOREIGN KEY (CustomerID) REFERENCES customers(CustomerID),
    FOREIGN KEY (ProductID) REFERENCES products(ProductID)
);
