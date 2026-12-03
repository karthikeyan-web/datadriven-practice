select count(severity) as low_severity_count from dq_checks where extract(year from run_at) = '2026' and lower(severity) = 'low';
