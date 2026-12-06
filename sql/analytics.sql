
-- =====================================
-- 1. TOTAL CUSTOMERS
-- =====================================

SELECT COUNT(*) AS total_customers
FROM customers;


-- =====================================
-- 2. TOTAL PRODUCTS
-- =====================================

SELECT COUNT(*) AS total_products
FROM products;


-- =====================================
-- 3. TOTAL ORDERS
-- =====================================

SELECT COUNT(*) AS total_orders
FROM orders;


-- =====================================
-- 4. TOTAL REVENUE
-- =====================================

SELECT ROUND(SUM(total_amount), 2) AS total_revenue
FROM orders;


-- =====================================
-- 5. AVERAGE ORDER VALUE
-- =====================================

SELECT ROUND(AVG(total_amount), 2) AS average_order_value
FROM orders;


-- =====================================
-- 6. TOTAL PRODUCTS SOLD
-- =====================================

SELECT SUM(quantity) AS total_products_sold
FROM orders;


-- =====================================
-- 7. ORDER STATUS DISTRIBUTION
-- =====================================

SELECT
    status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY status
ORDER BY total_orders DESC;


-- =====================================
-- 8. TOP 10 CUSTOMERS BY REVENUE
-- =====================================

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(o.total_amount), 2) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spent DESC
LIMIT 10;


-- QUERY 1: INNER JOIN

SELECT
    o.order_id,
    c.customer_name,
    p.product_name,
    o.quantity,
    o.total_amount,
    o.status
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
INNER JOIN products p
    ON o.product_id = p.product_id
ORDER BY o.order_id;


-- QUERY 2: LEFT JOIN

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING COUNT(o.order_id) = 0;


-- QUERY 3: GROUP BY + HAVING

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(o.total_amount), 2) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING SUM(o.total_amount) > 5000
ORDER BY total_spent DESC;


-- QUERY 4: SUBQUERY

SELECT
    order_id,
    customer_id,
    total_amount
FROM orders
WHERE total_amount > (
    SELECT AVG(total_amount)
    FROM orders
)
ORDER BY total_amount DESC;


-- QUERY 5: CTE

WITH customer_revenue AS (

    SELECT
        c.customer_id,
        c.customer_name,
        SUM(o.total_amount) AS revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.customer_name

)

SELECT
    customer_id,
    customer_name,
    ROUND(revenue, 2) AS total_revenue
FROM customer_revenue
ORDER BY revenue DESC;


-- QUERY 6: WINDOW FUNCTION

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(o.total_amount), 2) AS revenue,

    RANK() OVER (
        ORDER BY SUM(o.total_amount) DESC
    ) AS customer_rank

FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id

GROUP BY c.customer_id, c.customer_name
ORDER BY customer_rank;
