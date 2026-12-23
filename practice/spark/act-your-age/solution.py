# -- select u.age_bucket, sum(a.revenue) as total_revenue from users u join ad_impressions a on u.user_id = a.user_id where u.age_bucket is not null group by age_bucket order by total_revenue desc


from pyspark.sql import functions as f
from pyspark.sql.functions import col

result = spark.sql("""
  select u.age_bucket, sum(a.revenue) as total_revenue from users u join ad_impressions a on u.user_id = a.user_id where u.age_bucket is not null group by age_bucket order by total_revenue desc
  
  
  """)





result.show()
