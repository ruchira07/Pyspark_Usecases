"""
1. Python UDF — row by row

A normal Python UDF processes one row/value at a time.
This creates significant JVM ↔ Python serialization/deserialization overhead.
Performance: Slowest generally.

Spark
  |
  | row 1 → Python → result
  | row 2 → Python → result
  | row 3 → Python → result
"""
from pyspark.sql.functions import udf
from pyspark.sql.types import IntegerType
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("test").getOrCreate()

def cube(x):
    return x * x * x

cube_udf = udf(cube, IntegerType())


df = spark.createDataFrame([(1,), (2,), (3,)], ["num"])

df.withColumn("result", cube_udf("num")).show()

#can also register udf to use in sql based sql based transformations

spark.udf.register("cube_udf", cube_udf)

df.createOrReplaceTempView("test_tbl")
spark.sql("select num,cube_udf(num) as cube_of_num from test_tbl").show()
