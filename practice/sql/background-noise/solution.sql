select log_level, count(*) as entry_count from server_logs group by log_level
