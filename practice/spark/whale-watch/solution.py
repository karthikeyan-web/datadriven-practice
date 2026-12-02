# -- WITH cte AS
# (SELECT user_id,  SUM(total_amount) AS total_spend,  COUNT(transaction_id) AS txn_count,  round(AVG(total_amount),2) AS avg_txn_size

# -- FROM transactions
# -- GROUP BY user_id
# -- having count(transaction_id) > 12
# -- ORDER BY avg_txn_size DESC)



# -- SELECT  *
# -- FROM cte



from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("transactions")

l = (
  
  df.groupBy("user_id")
    .agg(
      f.sum("total_amount").alias("total_spend"),
      f.count("transaction_id").alias("txn_count"),
      f.round(f.avg("total_amount"),2).alias("avg_txn_size")
      )
    .filter(f.col("txn_count") > 12)
    .orderBy(f.col("avg_txn_size").desc())
    
    
  
  )

l.show()
