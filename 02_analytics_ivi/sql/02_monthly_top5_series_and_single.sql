-- ivi: Ежемесячный ТОП-5 сериалов и ТОП-5 единичного контента по количеству смотрящих людей
-- Сериал: content с compilation_id IS NOT NULL (входит в подборку)
-- Единичный контент: content с compilation_id IS NULL
-- Диалект: PostgreSQL

-- ТОП-5 сериалов по месяцам (по числу уникальных пользователей)
WITH series AS (
    SELECT compilation_id
    FROM content
    WHERE compilation_id IS NOT NULL
    GROUP BY compilation_id
),
monthly_series_users AS (
    SELECT
        DATE_TRUNC('month', w.show_date)::date AS month,
        c.compilation_id,
        COUNT(DISTINCT w.user_id) AS users_count
    FROM content_watch w
    JOIN content c ON c.content_id = w.content_id AND c.compilation_id IS NOT NULL
    GROUP BY DATE_TRUNC('month', w.show_date), c.compilation_id
),
ranked_series AS (
    SELECT
        month,
        compilation_id,
        users_count,
        ROW_NUMBER() OVER (PARTITION BY month ORDER BY users_count DESC) AS rn
    FROM monthly_series_users
)
SELECT month, compilation_id, users_count
FROM ranked_series
WHERE rn <= 5
ORDER BY month, rn;

-- ТОП-5 единичного контента по месяцам
WITH single_content AS (
    SELECT content_id FROM content WHERE compilation_id IS NULL
),
monthly_single_users AS (
    SELECT
        DATE_TRUNC('month', w.show_date)::date AS month,
        w.content_id,
        COUNT(DISTINCT w.user_id) AS users_count
    FROM content_watch w
    JOIN single_content s ON s.content_id = w.content_id
    GROUP BY DATE_TRUNC('month', w.show_date), w.content_id
),
ranked_single AS (
    SELECT
        month,
        content_id,
        users_count,
        ROW_NUMBER() OVER (PARTITION BY month ORDER BY users_count DESC) AS rn
    FROM monthly_single_users
)
SELECT month, content_id, users_count
FROM ranked_single
WHERE rn <= 5
ORDER BY month, rn;
