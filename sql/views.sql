
CREATE OR REPLACE VIEW vw_business_kpis AS

SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(total_amount), 2) AS total_revenue,
    ROUND(AVG(total_amount), 2) AS average_order_value,
    COUNT(DISTINCT customer_id) AS active_customers

FROM orders;


CREATE OR REPLACE VIEW vw_customer_revenue AS

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders,
    ROUND(SUM(o.total_amount), 2) AS total_spent

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

GROUP BY
    c.customer_id,
    c.customer_name;


CREATE OR REPLACE VIEW vw_product_performance AS

SELECT
    p.product_id,
    p.product_name,
    p.category,
    SUM(o.quantity) AS units_sold,
    ROUND(SUM(o.total_amount), 2) AS total_revenue

FROM products p

JOIN orders o
    ON p.product_id = o.product_id

GROUP BY
    p.product_id,
    p.product_name,
    p.category;


CREATE OR REPLACE VIEW vw_monthly_revenue AS

SELECT
    DATE_TRUNC('month', order_date)::DATE AS sales_month,
    COUNT(order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_amount), 2) AS monthly_revenue

FROM orders

GROUP BY DATE_TRUNC('month', order_date);


CREATE OR REPLACE VIEW vw_category_performance AS

SELECT
    p.category,
    SUM(o.quantity) AS units_sold,
    ROUND(SUM(o.total_amount), 2) AS total_revenue

FROM orders o

JOIN products p
    ON o.product_id = p.product_id

GROUP BY p.category;
