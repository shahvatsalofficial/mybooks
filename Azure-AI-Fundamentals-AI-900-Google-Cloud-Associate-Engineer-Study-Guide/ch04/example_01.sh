gcloud config set project finsight-gcp-prod
gcloud compute networks create vpc-finsight --subnet-mode=custom
gcloud compute networks subnets create sub-finsight-us-central1 \
  --network=vpc-finsight \
  --region=us-central1 \
  --range=10.20.0.0/20 \
  --enable-private-ip-google-access
