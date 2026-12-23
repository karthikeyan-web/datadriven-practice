select repo_name, count(*) as success_count from ci_builds where lower(status) = 'success' group by repo_name order by success_count desc
