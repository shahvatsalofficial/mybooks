gcloud kms keyrings create kr-finsight-audit --location=us-central1
gcloud kms keys create key-finsight-gcs \
  --keyring=kr-finsight-audit \
  --location=us-central1 \
  --purpose=encryption \
  --rotation-period=30d \
  --next-rotation-time=$(date -u -d "+30 days" +"%Y-%m-%dT%H:%M:%SZ")
gcloud kms keys list --keyring=kr-finsight-audit --location=us-central1
