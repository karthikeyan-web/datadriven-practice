select to_char(bill_date,'yyyy-mm') as billing_month, sum(amount) as total_spend from cloud_costs group by to_char(bill_date,'yyyy-mm')
order by total_spend desc limit 1
