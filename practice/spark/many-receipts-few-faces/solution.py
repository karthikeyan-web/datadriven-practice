# -- select sum(total_amount) as total_revenue, count(distinct user_id) as unique_customers from transactions 

from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("transactions");

l = (
  
  df.agg(
  f.sum("total_amount").alias("total_revenue"),
  f.countDistinct("user_id").alias("unique_customers")
  
  
  ))

# l = (
#   df.agg(
#     f.sum("total_amount").alias("total_revenue"),
#     f.countDistinct("user_id").alias("unique_customers")
#   )
# )

l.show()
