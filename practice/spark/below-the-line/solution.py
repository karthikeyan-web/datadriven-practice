# -- select count(severity) as low_severity_count from dq_checks where extract(year from run_at) = '2026' and lower(severity) = 'low';



from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("dq_checks")

l = (
  
  df.filter(
    (f.lower(f.col("severity")) == "low") & (f.year("run_at") == 2026)
  ).count()

  )
print(l)
