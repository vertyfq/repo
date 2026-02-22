-- ivi: На каждый день количество просмотров по монетизациям SVOD и AVOD
-- на платформах 10 и 11 за последние 30 дней
-- Диалект: PostgreSQL

SELECT
    DATE(w.show_date) AS day,
    c.paid_type,
    COUNT(w.watch_id) AS views_count
FROM content_watch w
JOIN content c ON c.content_id = w.content_id
WHERE c.paid_type IN ('SVOD', 'AVOD')
  AND w.platform IN (10, 11)
  AND w.show_date >= CURRENT_DATE - INTERVAL '30 days'
  AND w.show_date < CURRENT_DATE + INTERVAL '1 day'
GROUP BY DATE(w.show_date), c.paid_type
ORDER BY day, c.paid_type;
