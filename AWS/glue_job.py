import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Load data from S3
df = spark.read.option("header", True).csv("s3://raw-bucket-health-etl /enriched_data.csv")

# (Optional) Transform data here

# Write to output location
df.write.mode("overwrite").parquet("s3://curated-bucket-health-etl /enriched_data_parquet/")

job.commit()
