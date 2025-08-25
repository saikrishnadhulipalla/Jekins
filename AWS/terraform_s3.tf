provider "aws" {
  region = "us-east-1"
}

# Glue Job: heart_pipeline_etl_job
resource "aws_glue_job" "heart_pipeline_etl_job" {
  name     = "heart-pipeline-glue-job"
  role_arn = "arn:aws:iam::473557430062:role/AWSGlueServiceRole-hearet-pipeline"

  command {
    name            = "glueetl"
    script_location = "s3://raw-bucket-health-etl/scripts/glue_job.py"  # Make sure the file is here
    python_version  = "3"
  }

  default_arguments = {
    "--TempDir"                      = "s3://raw-bucket-health-etl/temp/"
    "--job-language"                = "python"
    "--enable-metrics"              = "true"
    "--enable-continuous-cloudwatch-log" = "true"
    "--database"                    = "heart_pipeline_db"
  }

  glue_version = "4.0"
  number_of_workers = 2
  worker_type       = "G.1X"

  execution_property {
    max_concurrent_runs = 1
  }
}
