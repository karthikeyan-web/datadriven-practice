SELECT
  err_id,
  message,
  svc_name,
  CASE
    WHEN LEN(message) BETWEEN 30 AND 31 THEN 'mid'
    WHEN LEN(message) >= 32 THEN 'long'
  END AS length_category
FROM err_tracks
WHERE (
    severity = 'Fatal'
    OR severity = 'fatal'
  )
  AND LEN(message) >= 30
