from pyspark.sql import SparkSession, Row, DataFrame, Window
from datetime import date

from pyspark.sql import functions as F

spark = SparkSession.builder.appName("Local Spark Test") \
    .master("spark://106.75.249.107:7077").getOrCreate()


data = [("James", "Smith", "USA", "CA", 92),
        ("Michael", "Rose", "USA", "NY", 93),
        ("Robert", "Williams", "USA", "NY", 90),
        ("Maria", "Jones", "USA", "FL", 95)]
columns = ["First Name", "Last Name", "Country", "State", "Score"]
df1 = spark.createDataFrame(data, schema=columns)
df2 = spark.createDataFrame(data[:2], schema=columns)
df1.join(df2, df1['First Name'] == df2['First Name'], 'leftsemi').show()
df1.groupby("Country").pivot("State").agg(F.countDistinct(F.col("First Name"), F.col("Last Name"))).show()
window_spec = Window.partitionBy("State").orderBy("State")
df1.withColumn("max", F.max("Score").over(window_spec)) \
    .withColumn("min", F.min("Score").over(window_spec)).show()

df: DataFrame = spark.createDataFrame([
    Row(a=1, b=2., c='string1', d=date(2000, 1, 1)),
    Row(a=2, b=3., c='string2', d=date(2000, 2, 1)),
    Row(a=4, b=5., c='string3', d=date(2000, 3, 1))
])

df.show()
df.printSchema()


spark.stop()