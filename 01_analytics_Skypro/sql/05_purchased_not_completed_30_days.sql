-- Задание 5: Количество пользователей, купивших курс, но не завершивших его в течение 30 дней
-- Таблица events: event_id, user_id, event_type ('registration', 'course_purchase', 'course_complete'), event_date
-- Диалект: PostgreSQL

WITH purchases AS (
    SELECT
        user_id,
        event_date AS purchase_date
    FROM events
    WHERE event_type = 'course_purchase'
),
completions AS (
    SELECT
        user_id,
        event_date AS complete_date
    FROM events
    WHERE event_type = 'course_complete'
)
SELECT COUNT(DISTINCT p.user_id) AS users_purchased_not_completed_30d
FROM purchases p
LEFT JOIN completions c
    ON c.user_id = p.user_id
    AND c.complete_date > p.purchase_date
    AND c.complete_date <= p.purchase_date + INTERVAL '30 days'
WHERE c.user_id IS NULL;
