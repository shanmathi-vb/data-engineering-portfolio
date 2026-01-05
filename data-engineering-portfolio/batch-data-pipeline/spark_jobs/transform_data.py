import os


from pyspark.sql import SparkSession


os.environ["HADOOP_HOME"] = "C:\\hadoop"

spark = SparkSession.builder \
    .appName("TransformData") \
    .getOrCreate()

input_path = r"C:\Users\Shanu\data-engineering-portfolio\batch-data-pipeline\data\processed\BigMart Sales_clean.csv"

df = spark.read.csv(
    input_path,
    header=True,
    inferSchema=True
)



df_transformed = df.groupBy("Item_Type") \
    .sum("Item_Outlet_Sales")

df_transformed.write.mode("overwrite") \
    .parquet("data/processed/Item_type_sales")

spark.stop()