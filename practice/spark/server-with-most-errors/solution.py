# -- select server_name, count(*) as error_count from server_logs where lower(log_level) = 'error' 
# -- group by server_name
# -- order by error_count desc, server_name asc

# -- limit 1

from pyspark.sql import functions as f
from pyspark.sql.functions import col

df = spark.read.table("server_logs")

l = (
    
  df.filter(f.lower(f.col("log_level")) == 'error')
    .groupBy(f.col("server_name"))
    .agg(f.count("*").alias("error_count"))
    .orderBy("error_count", ascending = False)
    .orderBy("server_name")
    .limit(1)
  
  )


l.show()
