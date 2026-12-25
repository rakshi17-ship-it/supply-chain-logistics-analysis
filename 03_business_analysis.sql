-- Project: Supply Chain & Logistics Performance Analysis
-- Author: Rakshitha
-- Tool: PostgreSQL
-- Dataset: DataCo Supply Chain
-- Total Records: 180519
-- Total Orders: 65752

-- Objective:
-- Analyze logistics performance, shipping delays,
-- regional efficiency and market profitability.


-- Create Supply Chain Table

CREATE TABLE supply_chain (
    type TEXT,
    actual_shipping_days INTEGER,
    scheduled_shipping_days INTEGER,
    benefit_per_order NUMERIC,
    sales_per_customer NUMERIC,
    delivery_status TEXT,
    late_delivery_risk INTEGER,
    category_id INTEGER,
    category_name TEXT,
    customer_city TEXT,
    customer_country TEXT,
    customer_id INTEGER,
    customer_segment TEXT,
    customer_state TEXT,
    department_id INTEGER,
    department_name TEXT,
    latitude NUMERIC,
    longitude NUMERIC,
    market TEXT,
    order_city TEXT,
    order_country TEXT,
    order_customer_id INTEGER,
    order_date TIMESTAMP,
    order_id INTEGER,
    order_item_cardprod_id INTEGER,
    order_item_discount NUMERIC,
    order_item_discount_rate NUMERIC,
    order_item_id INTEGER PRIMARY KEY,
    order_item_product_price NUMERIC,
    order_item_profit_ratio NUMERIC,
    order_item_quantity INTEGER,
    sales NUMERIC,
    order_item_total NUMERIC,
    order_profit_per_order NUMERIC,
    order_region TEXT,
    order_state TEXT,
    order_status TEXT,
    product_card_id INTEGER,
    product_category_id INTEGER,
    product_name TEXT,
    product_price NUMERIC,
    product_status INTEGER,
    shipping_date TIMESTAMP,
    shipping_mode TEXT,
    shipping_delay INTEGER,
    shipping_performance TEXT,
    order_year INTEGER,
    order_month INTEGER,
    order_month_name TEXT,
    order_quarter INTEGER,
    order_weekday TEXT,
    order_year_month TEXT
);

SELECT * FROM supply_chain;

SELECT COUNT(*) AS total_rows
FROM supply_chain

-- Verify imported data

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(DISTINCT order_item_id) AS unique_order_items,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM supply_chain;
 
-- Q1. What is the overall delivery performance?

WITH delivery_summary AS (
    SELECT
        COUNT(DISTINCT order_id) AS total_orders,

        COUNT(DISTINCT order_id) FILTER (
            WHERE delivery_status = 'Late delivery'
        ) AS late_orders,

        COUNT(DISTINCT order_id) FILTER (
            WHERE delivery_status IN (
                'Advance shipping', 'Shipping on time'
            )
        ) AS on_time_orders,

        COUNT(DISTINCT order_id) FILTER (
            WHERE delivery_status = 'Shipping canceled'
        ) AS cancelled_orders

    FROM supply_chain
)

SELECT *,
    ROUND(
        late_orders * 100.0 /
        NULLIF(total_orders - cancelled_orders, 0), 2
    ) AS late_delivery_rate,

    ROUND(
        on_time_orders * 100.0 /
        NULLIF(total_orders - cancelled_orders, 0), 2
    ) AS on_time_rate

FROM delivery_summary;

-- Q2. Which shipping mode has the highest late delivery rate?

SELECT
    shipping_mode,
    COUNT(DISTINCT order_id) AS total_orders,

    COUNT(DISTINCT CASE
        WHEN delivery_status = 'Late delivery'
        THEN order_id
    END) AS late_orders,

    ROUND(
        COUNT(DISTINCT CASE
            WHEN delivery_status = 'Late delivery'
            THEN order_id
        END) * 100.0 /
        COUNT(DISTINCT order_id), 2
    ) AS late_delivery_rate

FROM supply_chain
WHERE delivery_status <> 'Shipping canceled'
GROUP BY shipping_mode
ORDER BY late_delivery_rate DESC;

-- Q3. Which regions have the highest late delivery rates?

WITH region_analysis AS (
    SELECT
        order_region,
        COUNT(DISTINCT order_id) AS total_orders,

        COUNT(DISTINCT order_id) FILTER (
            WHERE delivery_status = 'Late delivery'
        ) AS late_orders

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY order_region
),

region_rates AS (
    SELECT *,
        ROUND(late_orders * 100.0 / total_orders, 2)
        AS late_delivery_rate
    FROM region_analysis
)

SELECT *,
    DENSE_RANK() OVER (
        ORDER BY late_delivery_rate DESC
    ) AS region_rank

FROM region_rates
ORDER BY region_rank, order_region
LIMIT 10;

-- Q4. Month-over-month late delivery performance

WITH monthly_performance AS (
    SELECT
        DATE_TRUNC('month', order_date)::DATE AS month,

        COUNT(DISTINCT order_id) AS total_orders,

        ROUND(
            COUNT(DISTINCT order_id) FILTER (
                WHERE delivery_status = 'Late delivery'
            ) * 100.0 /
            COUNT(DISTINCT order_id), 2
        ) AS late_delivery_rate

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY DATE_TRUNC('month', order_date)::DATE
)

SELECT
    month,
    total_orders,
    late_delivery_rate,

    LAG(late_delivery_rate) OVER (
        ORDER BY month
    ) AS previous_month_rate,

    late_delivery_rate -
    LAG(late_delivery_rate) OVER (
        ORDER BY month
    ) AS monthly_change

FROM monthly_performance
ORDER BY month;

-- Q5. Which categories contribute the most to late deliveries?

WITH category_delays AS (
    SELECT
        category_name,
        COUNT(*) AS total_items,

        COUNT(*) FILTER (
            WHERE delivery_status = 'Late delivery'
        ) AS late_items

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY category_name
)

SELECT
    category_name,
    total_items,
    late_items,

    ROUND(late_items * 100.0 / total_items, 2)
        AS late_delivery_rate,

    ROUND(
        late_items * 100.0 /
        SUM(late_items) OVER (), 2
    ) AS delay_contribution_pct

FROM category_delays
ORDER BY late_items DESC
LIMIT 10;

-- Q6. Which markets have the most severe shipping delays?

WITH unique_orders AS (
    SELECT DISTINCT
        order_id,
        market,
        shipping_delay,
        delivery_status
    FROM supply_chain
)

SELECT
    market,
    COUNT(*) AS late_orders,
    ROUND(AVG(shipping_delay), 2) AS avg_delay_days,
    MAX(shipping_delay) AS max_delay_days,
    SUM(shipping_delay) AS total_delay_days

FROM unique_orders
WHERE delivery_status = 'Late delivery'
GROUP BY market
ORDER BY avg_delay_days DESC;

-- Q7. Which markets generate the highest sales and profit?

WITH market_performance AS (
    SELECT
        market,
        COUNT(DISTINCT order_id) AS total_orders,
        ROUND(SUM(order_item_total), 2) AS total_sales,
        ROUND(SUM(order_profit_per_order), 2) AS total_profit,

        ROUND(
            SUM(order_profit_per_order) * 100.0 /
            NULLIF(SUM(order_item_total), 0), 2
        ) AS profit_margin

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY market
)

SELECT *,
    DENSE_RANK() OVER (
        ORDER BY total_profit DESC
    ) AS profit_rank

FROM market_performance
ORDER BY profit_rank;

-- Q8. Which markets have above-average late delivery rates?

WITH market_delays AS (
    SELECT
        market,
        COUNT(DISTINCT order_id) AS total_orders,

        ROUND(
            COUNT(DISTINCT order_id) FILTER (
                WHERE delivery_status = 'Late delivery'
            ) * 100.0 /
            COUNT(DISTINCT order_id), 2
        ) AS late_delivery_rate

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY market
)

SELECT *
FROM market_delays

WHERE late_delivery_rate > (
    SELECT
        COUNT(DISTINCT order_id) FILTER (
            WHERE delivery_status = 'Late delivery'
        ) * 100.0 /
        COUNT(DISTINCT order_id)

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
)

ORDER BY late_delivery_rate DESC;

-- Q9. Which customer segments experience the most delivery delays?

SELECT
    customer_segment,
    COUNT(DISTINCT customer_id) AS total_customers,
    COUNT(DISTINCT order_id) AS total_orders,

    COUNT(DISTINCT order_id) FILTER (
        WHERE delivery_status = 'Late delivery'
    ) AS late_orders,

    ROUND(
        COUNT(DISTINCT order_id) FILTER (
            WHERE delivery_status = 'Late delivery'
        ) * 100.0 /
        COUNT(DISTINCT order_id), 2
    ) AS late_delivery_rate

FROM supply_chain
WHERE delivery_status <> 'Shipping canceled'
GROUP BY customer_segment
ORDER BY late_delivery_rate DESC;

-- Q10. Worst-performing shipping modes within each market

WITH shipping_performance AS (
    SELECT
        market,
        shipping_mode,
        COUNT(DISTINCT order_id) AS total_orders,

        ROUND(
            COUNT(DISTINCT order_id) FILTER (
                WHERE delivery_status = 'Late delivery'
            ) * 100.0 /
            COUNT(DISTINCT order_id), 2
        ) AS late_delivery_rate

    FROM supply_chain
    WHERE delivery_status <> 'Shipping canceled'
    GROUP BY market, shipping_mode
),

ranked_performance AS (
    SELECT *,
        DENSE_RANK() OVER (
            PARTITION BY market
            ORDER BY late_delivery_rate DESC
        ) AS performance_rank

    FROM shipping_performance
)

SELECT *
FROM ranked_performance
WHERE performance_rank = 1
ORDER BY late_delivery_rate DESC;





























































































