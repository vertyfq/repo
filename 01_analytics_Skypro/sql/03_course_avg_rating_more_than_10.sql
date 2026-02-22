-- Задание 3: Название курса и средняя оценка для каждого курса с количеством оценок > 10
-- Таблицы: courses (course_id, course_name), ratings (rating_id, course_id, user_id, rating 1-5)
-- Диалект: PostgreSQL

SELECT
    c.course_name,
    ROUND(AVG(r.rating)::numeric, 2) AS avg_rating
FROM courses c
JOIN ratings r ON r.course_id = c.course_id
GROUP BY c.course_id, c.course_name
HAVING COUNT(r.rating_id) > 10
ORDER BY avg_rating DESC;
