"""
3. Arrow-based execution

Apache Arrow is essentially the high-speed data interchange layer between Spark and Python.
So instead of sending thousands/millions of individual Python objects, 
Spark can transfer columnar batches efficiently.

WITHOUT ARROW
Spark JVM
   ↓
serialize individual Python objects
   ↓
Python
   ↓
serialize
   ↓
Spark JVM
============================================================================

WITH ARROW
Spark JVM
   ↓
Columnar data
   ↓
Apache Arrow
   ↓
Python / Pandas
   ↓
Apache Arrow
   ↓
Spark JVM


Python UDF = how your Python function executes

Pandas UDF = vectorized Python UDF API

Arrow = efficient columnar data transport/execution mechanism between Spark and Python
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import DoubleType

spark = SparkSession.builder \
    .appName("ArrowUDFExample") \
    .getOrCreate()

data = [
    ("Himanshu", 50000.0),
    ("Rahul", 60000.0),
    ("Amit", 70000.0)
]

df = spark.createDataFrame(
    data,
    ["name", "salary"]
)

@udf(returnType=DoubleType(), useArrow=True)
def salary_with_bonus(salary):
    return salary * 1.10

result_df = df.withColumn(
    "salary_with_bonus",
    salary_with_bonus("salary")
)

result_df.show()

