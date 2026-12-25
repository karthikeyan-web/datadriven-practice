select env_name, count(*) as deploy_count from deploy_logs group by env_name
