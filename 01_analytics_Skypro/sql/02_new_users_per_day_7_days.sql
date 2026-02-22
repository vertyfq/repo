-- Задание 2: Количество новых пользователей по дням за последние 7 дней
-- Таблица users: user_id, name, email, registration_date
-- Диалект: PostgreSQL

SELECT
    registration_date::date AS reg_date,
    COUNT(user_id) AS new_users_count
FROM users
WHERE registration_date >= CURRENT_DATE - INTERVAL '7 days'
  AND registration_date < CURRENT_DATE + INTERVAL '1 day'
GROUP BY registration_date::date
ORDER BY reg_date;
