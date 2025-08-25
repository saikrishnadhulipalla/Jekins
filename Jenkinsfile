pipeline {
  agent any

  environment {
    AWS_REGION = "us-east-1"
  }

  stages {
    stage('Install Dependencies') {
      steps {
        sh 'pip install -r requirements.txt'
      }
    }

    stage('Run ETL') {
      steps {
        sh 'python scripts/transform_data.py'
      }
    }

    stage('Upload to Curated S3') {
      steps {
        sh './aws/s3_upload.sh'
      }
    }
  }

  post {
    success {
      echo '✅ Pipeline completed successfully!'
    }
    failure {
      echo '❌ Pipeline failed. Check logs!'
    }
  }
}
