from pyspark.sql import DataFrame


class ReadWrite:

    def __init__(self, spark):
        self.spark = spark

    def read_table(self, table_name: str) -> DataFrame:
        return self.spark.table(table_name)

    def write_table(self, df: DataFrame, table_name: str, mode="overwrite"):
        (
            df.write
            .format("delta")
            .mode(mode)
            .saveAsTable(table_name)
        )