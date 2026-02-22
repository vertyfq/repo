-- Задание 4: Количество активных пользователей на определённую дату
-- (пользователи, у которых есть хотя бы один текущий курс)
-- Таблица user_courses: user_id, course_id, start_date, end_date
-- Диалект: PostgreSQL
-- Подставьте нужную дату в условие ниже (например '2024-06-15')

SELECT COUNT(DISTINCT user_id) AS active_users_count
FROM user_courses
WHERE start_date <= '2024-06-15'
  AND (end_date IS NULL OR end_date >= '2024-06-15');
