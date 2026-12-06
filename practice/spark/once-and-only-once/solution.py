# -- select endpoint, max(latency) as rarest_highest from api_calls group by endpoint  order by rarest_highest desc



from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("api_calls")

l = (
    
  df.groupBy("endpoint")
    .agg(f.max("latency").alias("rarest_highest"))
    .orderBy(f.col("rarest_highest"),ascending=False)
    
  )

l.show()
