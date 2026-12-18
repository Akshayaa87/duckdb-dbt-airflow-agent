SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    SUM(o.amount) AS total_sales

FROM {{ ref('stg_orders') }} o

JOIN {{ ref('stg_customers') }} c
    ON o.customer_id = c.customer_id

GROUP BY
    c.customer_id,
    c.customer_name,
    c.city
