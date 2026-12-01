select svc_name, sum(amount) as total_cost from cloud_costs where region = 'us-west-2' group by svc_name
order by total_cost desc
