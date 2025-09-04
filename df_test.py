import os
from pyspark.sql import SparkSession, Row, DataFrame
from datetime import date

os.environ['SPARK_HOME'] = 'C:\\Users\\chenq\\Spark\\spark-4.0.0-bin-hadoop3'
os.environ['PYSPARK_PYTHON'] = 'C:\\Users\\chenq\\PycharmProjects\\PythonProject\\.venv\\Scripts\\python.exe'

spark = SparkSession.builder \
    .appName("Local Spark Test") \
    .master("local[*]") \
    .getOrCreate()

# 测试数据
data = [("James", "Smith", "USA", "CA"),
        ("Michael", "Rose", "USA", "NY"),
        ("Robert", "Williams", "USA", "CA"),
        ("Maria", "Jones", "USA", "FL")]
columns = ["First Name", "Last Name", "Country", "State"]
df1 = spark.createDataFrame(data, schema=columns)
df1 = df1.filter(df1['First Name'].contains("Robert")).cache()
df1.show()

df2 = spark.createDataFrame(data[:2], schema=columns)
df1.join(df2, df1['First Name'] == df2['First Name'], 'leftsemi').show()


df: DataFrame = spark.createDataFrame([
    Row(a=1, b=2., c='string1', d=date(2000, 1, 1)),
    Row(a=2, b=3., c='string2', d=date(2000, 2, 1)),
    Row(a=4, b=5., c='string3', d=date(2000, 3, 1))
])

df.show()
df.printSchema()
