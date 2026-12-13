SELECT distinct
  TO_CHAR(start_at, 'YYYY-MM-DD') AS run_date
FROM data_pipes
WHERE start_at < DATE '2026-05-01'
  order by run_date
