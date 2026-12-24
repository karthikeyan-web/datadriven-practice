# -- SELECT
# --   category,
# --   SUM(amount) AS total_amount,
# --   COUNT(*) AS line_items,
# --   AVG(amount) AS avg_cost_per_item
# -- FROM cost_allocs
# -- WHERE acct_id IS NOT NULL
# -- GROUP BY category
# -- ORDER BY total_amount DESC


from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df =  spark.read.table("cost_allocs");

l = (
  df.filter(f.col("acct_id").isNotNull())
    .groupBy(f.col("category"))
    .agg(
      f.sum("amount").alias("total_amount"),
      f.count("*").alias("line_items"),
      f.avg("amount").alias("avg_cost_per_item")
      )
  .orderBy(f.col("total_amount"),ascending= False)
  
  )

l.show()
