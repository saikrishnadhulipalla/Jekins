#!/bin/bash

# ------------ Settings ------------
BUCKET="curated-bucket-health-etl"               # ✅ Use the curated S3 bucket
SOURCE_FILE="raw_data/enriched_data.csv"            # ✅ Local file path after ETL
DEST_PATH="s3://curated-bucket-health-etl/enriched_data.csv"           # ✅ Folder in S3 for curated data
# ----------------------------------

echo "📤 Uploading $SOURCE_FILE to s3://$BUCKET/$DEST_PATH ..."

# Upload to S3
aws s3 cp "$SOURCE_FILE" "s3://$BUCKET/$DEST_PATH"

# Check result
if [ $? -eq 0 ]; then
    echo "✅ Upload successful to curated zone!"
else
    echo "❌ Upload failed. Check AWS CLI config and file path."
    exit 1
fi
