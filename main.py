from pyspark.sql import SparkSession
from pyspark.sql.functions import upper

from read_write import ReadWrite

# Create Spark Session
spark = SparkSession.builder.getOrCreate()

# Initialize class
rw = ReadWrite(spark)

# Read table
df = rw.read_table("data_modellig.raw.customers")

# Transformation
df_transformed = (
    df.withColumn(
        "first_name",
        upper(df.first_name)
    )
)

# Write table
rw.write_table(
    df_transformed,
    "data_modelling.gold.customers",
    mode="overwrite"
)

print("Data processed successfully")