-- name: KPIs | Business KPIs
SELECT COUNT(DISTINCT o.id) AS orders_count, COUNT(DISTINCT o.customer_id) AS customers_count,
       SUM(i.quantity * p.price) AS revenue,
       ROUND(SUM(i.quantity * p.price) / COUNT(DISTINCT o.id), 2) AS avg_order_value
FROM orders o JOIN order_items i ON i.order_id = o.id JOIN products p ON p.id = i.product_id;
-- name: Aggregations | Revenue by region and category
SELECT c.region, p.category, SUM(i.quantity * p.price) AS revenue
FROM customers c JOIN orders o ON o.customer_id = c.id
JOIN order_items i ON i.order_id = o.id JOIN products p ON p.id = i.product_id
GROUP BY c.region, p.category ORDER BY c.region, revenue DESC;
-- name: Window functions | Monthly revenue, running total and growth
WITH m AS (
  SELECT DATE_FORMAT(o.order_date, '%Y-%m') AS month, SUM(i.quantity * p.price) AS revenue
  FROM orders o JOIN order_items i ON i.order_id = o.id JOIN products p ON p.id = i.product_id
  GROUP BY month)
SELECT month, revenue, SUM(revenue) OVER (ORDER BY month) AS running_total,
       ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS growth_pct
FROM m ORDER BY month;
-- name: Window functions | Top 3 products in each category
WITH s AS (
  SELECT p.category, p.name, SUM(i.quantity * p.price) AS revenue
  FROM products p JOIN order_items i ON i.product_id = p.id GROUP BY p.category, p.id, p.name),
r AS (SELECT s.*, DENSE_RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS position FROM s)
SELECT * FROM r WHERE position <= 3 ORDER BY category, position;
-- name: Subqueries | Customers spending above average
WITH t AS (
  SELECT c.id, c.name, c.region, SUM(i.quantity * p.price) AS spent
  FROM customers c JOIN orders o ON o.customer_id = c.id
  JOIN order_items i ON i.order_id = o.id JOIN products p ON p.id = i.product_id
  GROUP BY c.id, c.name, c.region)
SELECT name, region, spent FROM t WHERE spent > (SELECT AVG(spent) FROM t) ORDER BY spent DESC LIMIT 20;
-- name: JOINs | Latest order lines with customer and product (INNER JOIN)
SELECT o.id AS order_id, o.order_date, c.name AS customer, c.region, p.name AS product, i.quantity,
       i.quantity * p.price AS amount
FROM orders o JOIN customers c ON c.id = o.customer_id
JOIN order_items i ON i.order_id = o.id JOIN products p ON p.id = i.product_id
ORDER BY o.order_date DESC, o.id DESC, p.name LIMIT 50;
