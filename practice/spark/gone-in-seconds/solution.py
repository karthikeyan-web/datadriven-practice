from pyspark.sql import functions as f
from pyspark.sql.functions import col

df = spark.read.table("user_sessions")

l = (
    
  df.filter(
    (f.col("session_duration_sec") < 100) & 
    (f.year(f.col("session_start")) == '2026'))
  .select("session_id","user_id","session_duration_sec")  
  
  )


l.show()
