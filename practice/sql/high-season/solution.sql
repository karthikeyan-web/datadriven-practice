with cte as (
    
      select to_char("transaction_date", 'YYYY-mm') as sales_month, sum(total_amount) as total_sales, rank()  over(order by sum(total_amount) desc) as rnk  from transactions group by sales_month 

)


select sales_month, total_sales from cte limit 3
