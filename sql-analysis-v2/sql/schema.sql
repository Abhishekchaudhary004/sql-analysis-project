DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
CREATE TABLE customers (id INT PRIMARY KEY, name VARCHAR(60) NOT NULL, region VARCHAR(20) NOT NULL);
CREATE TABLE products (id INT PRIMARY KEY, name VARCHAR(60) NOT NULL, category VARCHAR(30) NOT NULL, price DECIMAL(10,2) NOT NULL);
CREATE TABLE orders (id INT PRIMARY KEY, customer_id INT NOT NULL, order_date DATE NOT NULL,
  FOREIGN KEY (customer_id) REFERENCES customers(id), INDEX (order_date));
CREATE TABLE order_items (id INT AUTO_INCREMENT PRIMARY KEY, order_id INT NOT NULL, product_id INT NOT NULL, quantity INT NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES products(id));
