# --select env_name, count(*) as deploy_count from deploy_logs group by env_name
from pyspark.sql import functions as f
from pyspark.sql.functions import col


df = spark.read.table("deploy_logs")

l = (
  
    df.groupBy("env_name")
      .agg(f.count("*").alias("deploy_count"))
  
)

l.show()
