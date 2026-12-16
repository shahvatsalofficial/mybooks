gcloud kms keyrings create kr-finsight-prod --location=us-central1
gcloud kms keys create key-finsight-bq \
  --keyring=kr-finsight-prod \
  --location=us-central1 \
  --purpose=encryption \
  --rotation-period=90d \
  --next-rotation-time=$(date -u -d "+90 days" +"%Y-%m-%dT%H:%M:%SZ")
