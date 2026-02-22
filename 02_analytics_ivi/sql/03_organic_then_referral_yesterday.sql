-- ivi: Пользователи, у которых вчера был сначала просмотр с organic, сразу следом — с referral
-- Диалект: PostgreSQL

WITH yesterday_views AS (
    SELECT
        user_id,
        show_date,
        utm_medium,
        LAG(utm_medium) OVER (PARTITION BY user_id ORDER BY show_date) AS prev_medium
    FROM content_watch
    WHERE show_date::date = CURRENT_DATE - INTERVAL '1 day'
)
SELECT DISTINCT user_id
FROM yesterday_views
WHERE prev_medium = 'organic' AND utm_medium = 'referral'
ORDER BY user_id;
