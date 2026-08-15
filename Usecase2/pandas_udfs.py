"""
2. Pandas UDF — vectorized/batch processing

Pandas UDF processes a batch of rows at once using Pandas/Arrow.
This dramatically reduces the number of JVM ↔ Python conversions.
Performance: Much faster than traditional Python UDF.
[1, 2, 3, 4, 5]
        ↓
      Arrow
        ↓
   Pandas Series
        ↓
 [1, 4, 9, 16, 25]
"""

from pyspark.sql.functions import pandas_udf
from pyspark.sql.types import IntegerType
import pandas as pd
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("pandas_UDF_test").getOrCreate()

@pandas_udf(IntegerType())
def square_pandas(s: pd.Series) -> pd.Series:
    return s * s

df = spark.createDataFrame([(1,), (2,), (3,)], ["num"])

df.withColumn("result", square_pandas("num")).show()