# -- select svc_name, sum(amount) as total_cost from cloud_costs where region = 'us-west-2' group by svc_name
# -- order by total_cost desc




from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("cloud_costs")

l = (
  df.where(f.col("region") == 'us-west-2')
    .groupBy("svc_name")
    .agg(f.sum("amount").alias("total_cost"))
    .orderBy(f.col("total_cost"),ascending=False)
  
  
  )

l.show()
