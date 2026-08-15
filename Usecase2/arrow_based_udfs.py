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

