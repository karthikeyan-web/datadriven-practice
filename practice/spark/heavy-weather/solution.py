# -- select to_char(bill_date,'yyyy-mm') as billing_month, sum(amount) as total_spend from cloud_costs group by to_char(bill_date,'yyyy-mm')
# -- order by total_spend desc limit 1


from pyspark.sql import functions as f
from pyspark.sql.functions import col

df = spark.read.table("cloud_costs")

l = (
    df.withColumn("billing_month",f.date_format("bill_date","yyyy-MM"))
      .groupBy("billing_month")
      .agg(f.sum("amount").alias("total_spend"))
      .orderBy(f.col("total_spend"),ascending = False)
      .select("billing_month","total_spend")
      .limit(1)
  )


l.show()
