select server_name, count(*) as error_count from server_logs where lower(log_level) = 'error' 
group by server_name
order by error_count desc, server_name asc

limit 1
