1.things to consider when u convert local pyspark code into datproc pyspark code 

When running PySpark on a local machine, we specify `master("local[*]")` to use all available CPU cores on that machine.

**Local PySpark code:**

```
spark = SparkSession.builder \    .appName("ETL") \    .master("local[*]") \    .getOrCreate()
```

**Dataproc PySpark code:**

```
spark = SparkSession.builder \    .appName("ETL") \    .getOrCreate()
```

**Why remove it?**

- `local[*]` runs Spark only on a single machine.
- Dataproc uses YARN by default to manage cluster resources.
- Removing `master("local[*]")` allows Spark to use the cluster's configured master and distribute processing across worker nodes.

**If we don't remove it, Spark will run in local mode instead of utilizing the distributed cluster resources.**
     Replace local file paths with GCS paths.

Remove local master configurations.
Configure required dependencies, IAM permissions and Spark resources.
Upload the Python script to GCS and submit it as a Dataproc job.
=========================================================================================================================
Partition Pruning -> Skip folders
Predicate Pushdown -> Skip rows
Column Pruning -> Skip unnecessary columns in Spark plan
Projection Pushdown -> Skip unnecessary columns at storage read

Partition pruning reduces partitions scanned, predicate pushdown reduces rows scanned, column pruning removes unused columns from Spark's execution plan, and projection pushdown ensures only those required columns are physically read from the source.
