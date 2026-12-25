SELECT
  c.view_id,
  c.content_id,
  c.viewed_at,
  c.watch_seconds
FROM content_views AS c
JOIN users AS u
  ON u.user_id = c.user_id
WHERE LOWER(u.username) LIKE 'a%'
ORDER BY c.viewed_at asc
