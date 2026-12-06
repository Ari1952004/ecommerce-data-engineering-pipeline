
SELECT
    DATE_TRUNC('month', order_date)::DATE AS sales_month,
    COUNT(order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_amount), 2) AS monthly_revenue
FROM orders
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;


SELECT
    DATE_TRUNC('month', order_date)::DATE AS sales_month,
    ROUND(AVG(total_amount), 2) AS average_order_value
FROM orders
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;


WITH monthly_sales AS (

    SELECT
        DATE_TRUNC('month', order_date)::DATE AS sales_month,
        SUM(total_amount) AS revenue
    FROM orders
    GROUP BY DATE_TRUNC('month', order_date)

),

sales_with_previous AS (

    SELECT
        sales_month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue
    FROM monthly_sales

)

SELECT
    sales_month,
    ROUND(revenue, 2) AS current_revenue,
    ROUND(previous_month_revenue, 2) AS previous_revenue,

    ROUND(
        (revenue - previous_month_revenue)
        * 100.0 / NULLIF(previous_month_revenue, 0),
        2
    ) AS growth_percentage

FROM sales_with_previous
ORDER BY sales_month;


SELECT
    DATE_TRUNC('month', o.order_date)::DATE AS sales_month,
    p.category,
    SUM(o.quantity) AS units_sold,
    ROUND(SUM(o.total_amount), 2) AS revenue

FROM orders o
JOIN products p
    ON o.product_id = p.product_id

GROUP BY
    DATE_TRUNC('month', o.order_date),
    p.category

ORDER BY sales_month, revenue DESC;


WITH monthly_product_sales AS (

    SELECT
        DATE_TRUNC('month', o.order_date)::DATE AS sales_month,
        p.product_name,
        SUM(o.quantity) AS units_sold,
        SUM(o.total_amount) AS revenue

    FROM orders o
    JOIN products p
        ON o.product_id = p.product_id

    GROUP BY
        DATE_TRUNC('month', o.order_date),
        p.product_name

),

ranked_products AS (

    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY sales_month
            ORDER BY units_sold DESC, revenue DESC
        ) AS product_rank

    FROM monthly_product_sales

)

SELECT
    sales_month,
    product_name,
    units_sold,
    ROUND(revenue, 2) AS revenue

FROM ranked_products
WHERE product_rank = 1
ORDER BY sales_month;
