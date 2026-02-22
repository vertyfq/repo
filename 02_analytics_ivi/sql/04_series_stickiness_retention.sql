-- ivi Задание 2: Метрики "цепляемость" сериала и ретеншн
-- Диалект: PostgreSQL

-- 4.1 Цепляемость сериала: доля пользователей, досмотревших до N-й серии (например 3-й)
-- при наличии хотя бы 3–4 серий. Можно сравнивать сериалы по этой доле.
-- compilations с количеством эпизодов >= 3
WITH compilation_episodes AS (
    SELECT
        compilation_id,
        MAX(episode) AS max_episode
    FROM content
    WHERE compilation_id IS NOT NULL AND episode IS NOT NULL
    GROUP BY compilation_id
    HAVING MAX(episode) >= 3
),
user_progress AS (
    SELECT
        c.compilation_id,
        w.user_id,
        MAX(c.episode) AS max_watched_episode
    FROM content_watch w
    JOIN content c ON c.content_id = w.content_id AND c.compilation_id IS NOT NULL
    JOIN compilation_episodes ce ON ce.compilation_id = c.compilation_id
    GROUP BY c.compilation_id, w.user_id
)
SELECT
    compilation_id,
    COUNT(DISTINCT user_id) AS users_started,
    COUNT(DISTINCT CASE WHEN max_watched_episode >= 3 THEN user_id END) AS users_reached_ep3,
    ROUND(
        100.0 * COUNT(DISTINCT CASE WHEN max_watched_episode >= 3 THEN user_id END)
        / NULLIF(COUNT(DISTINCT user_id), 0),
        2
    ) AS pct_reached_ep3
FROM user_progress
GROUP BY compilation_id
ORDER BY pct_reached_ep3 DESC;

-- 4.2 Ретеншн по сегментам (пример: по платформе первого просмотра)
-- Сегмент = платформа первого просмотра; ретеншн = доля вернувшихся в следующую неделю
WITH user_first_week AS (
    SELECT
        user_id,
        MIN(DATE_TRUNC('week', show_date)) AS first_week
    FROM content_watch
    GROUP BY user_id
),
user_first_platform AS (
    SELECT DISTINCT ON (w.user_id)
        w.user_id,
        w.platform
    FROM content_watch w
    JOIN user_first_week u ON u.user_id = w.user_id AND DATE_TRUNC('week', w.show_date) = u.first_week
    ORDER BY w.user_id, w.show_date
),
returned AS (
    SELECT DISTINCT w.user_id, ufp.platform
    FROM content_watch w
    JOIN user_first_platform ufp ON ufp.user_id = w.user_id
    JOIN user_first_week ufw ON ufw.user_id = w.user_id
    WHERE w.show_date > ufw.first_week
      AND w.show_date <= ufw.first_week + INTERVAL '7 days'
)
SELECT
    ufp.platform,
    COUNT(DISTINCT ufp.user_id) AS users_segment,
    COUNT(DISTINCT r.user_id) AS users_returned,
    ROUND(100.0 * COUNT(DISTINCT r.user_id) / NULLIF(COUNT(DISTINCT ufp.user_id), 0), 2) AS retention_pct
FROM user_first_platform ufp
LEFT JOIN returned r ON r.user_id = ufp.user_id AND r.platform = ufp.platform
GROUP BY ufp.platform
ORDER BY ufp.platform;
