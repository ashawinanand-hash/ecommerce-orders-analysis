-- E-commerce Orders Analysis: analytical SQL queries
-- Table: ecommerce_orders(order_id, order_date, city, category,
--        payment_method, order_value, delivery_days, returned)
-- Dataset is synthetic (6,000 orders, 2025). Syntax: standard SQL / SQLite.

-- Q1: Revenue, orders, average order value and return rate by category
SELECT
    category,
    COUNT(*)                                AS orders,
    SUM(order_value)                        AS revenue,
    ROUND(AVG(order_value), 2)              AS avg_order_value,
    ROUND(AVG(returned) * 100, 2)           AS return_rate_pct,
    ROUND(SUM(order_value) * 100.0
          / SUM(SUM(order_value)) OVER (), 2) AS revenue_share_pct
FROM ecommerce_orders
GROUP BY category
ORDER BY revenue DESC;

-- Q2: Top cities by revenue with order share
SELECT
    city,
    COUNT(*)                                AS orders,
    SUM(order_value)                        AS revenue,
    ROUND(COUNT(*) * 100.0
          / SUM(COUNT(*)) OVER (), 2)       AS order_share_pct
FROM ecommerce_orders
GROUP BY city
ORDER BY revenue DESC
LIMIT 5;

-- Q3: Monthly orders and revenue trend with month-on-month growth (LAG)
WITH monthly AS (
    SELECT
        strftime('%Y-%m', order_date) AS month,
        COUNT(*)                      AS orders,
        SUM(order_value)              AS revenue
    FROM ecommerce_orders
    GROUP BY month
)
SELECT
    month,
    orders,
    revenue,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY month)) * 100.0
          / LAG(revenue) OVER (ORDER BY month), 2) AS revenue_growth_pct
FROM monthly
ORDER BY month;

-- Q4: Payment method popularity and average order value
SELECT
    payment_method,
    COUNT(*)                    AS orders,
    ROUND(COUNT(*) * 100.0
          / SUM(COUNT(*)) OVER (), 2) AS order_share_pct,
    ROUND(AVG(order_value), 2)  AS avg_order_value
FROM ecommerce_orders
GROUP BY payment_method
ORDER BY orders DESC;

-- Q5: Does slower delivery increase returns?
SELECT
    CASE
        WHEN delivery_days <= 2 THEN 'Fast (1-2 days)'
        WHEN delivery_days <= 5 THEN 'Normal (3-5 days)'
        ELSE 'Slow (6+ days)'
    END                         AS delivery_band,
    COUNT(*)                    AS orders,
    ROUND(AVG(returned) * 100, 2) AS return_rate_pct
FROM ecommerce_orders
GROUP BY delivery_band
ORDER BY MIN(delivery_days);

-- Q6: Rank categories by revenue inside each city (RANK window function)
WITH city_category AS (
    SELECT city, category, SUM(order_value) AS revenue
    FROM ecommerce_orders
    GROUP BY city, category
)
SELECT
    city,
    category,
    revenue,
    RANK() OVER (PARTITION BY city ORDER BY revenue DESC) AS category_rank_in_city
FROM city_category
ORDER BY city, category_rank_in_city;
