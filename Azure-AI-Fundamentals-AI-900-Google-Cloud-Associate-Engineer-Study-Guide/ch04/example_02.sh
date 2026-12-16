gcloud iam service-accounts create sa-finsight-gke \
  --display-name="FinSight GKE Node SA"
for ROLE in roles/logging.logWriter roles/monitoring.metricWriter roles/artifactregistry.reader; do
  gcloud projects add-iam-policy-binding finsight-gcp-prod \
    --member="serviceAccount:sa-finsight-gke@finsight-gcp-prod.iam.gserviceaccount.com" \
    --role="$ROLE"
done
