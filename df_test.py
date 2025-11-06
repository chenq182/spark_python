from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Local Spark Test") \
    .master("spark://106.75.249.107:7077").getOrCreate()

d = spark.read.csv("/opt/spark/data/test.csv", header=True, inferSchema=True)
d.show()
d.printSchema()

spark.stop()