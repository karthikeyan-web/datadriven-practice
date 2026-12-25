# -- SELECT
# --   c.view_id,
# --   c.content_id,
# --   c.viewed_at,
# --   c.watch_seconds
# -- FROM content_views AS c
# -- JOIN users AS u
# --   ON u.user_id = c.user_id
# -- WHERE LOWER(u.username) LIKE 'a%'
# -- ORDER BY c.viewed_at asc 

from pyspark.sql import functions as f
from pyspark.sql.functions import col;

df = spark.read.table("content_views")
c = spark.read.table("users")

l = (
  
  df.join(c,"user_id", "inner")
    .filter(f.lower(f.col("username")).like('a%'))
    .select(
    "view_id",
    "content_id",
    "viewed_at",
    "watch_seconds"
    )
    .orderBy(f.col("viewed_at"),ascending=True)
)

l.show()
