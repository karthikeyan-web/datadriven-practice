# -- select log_level, count(*) as entry_count from server_logs group by log_level

from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("server_logs")

l = (
  
  df.groupBy("log_level")
    .agg(f.count("*").alias("entry_count"))
)

l.show()
