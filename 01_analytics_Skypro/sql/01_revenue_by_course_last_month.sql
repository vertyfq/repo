-- Задание 1: Сумма выручки по каждому курсу за последний месяц
-- Таблица orders: order_id, course_id, user_id, order_date, price
-- Диалект: PostgreSQL

SELECT
    course_id,
    SUM(price) AS total_revenue
FROM orders
WHERE order_date >= DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')
  AND order_date < DATE_TRUNC('month', CURRENT_DATE)
GROUP BY course_id
ORDER BY total_revenue DESC;
