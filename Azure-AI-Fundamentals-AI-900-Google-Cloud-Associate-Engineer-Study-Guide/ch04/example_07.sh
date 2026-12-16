gcloud iam roles create FinSightVmOperator \
  --project=finsight-gcp-prod \
  --title="FinSight VM Operator" \
  --permissions=compute.instances.list,compute.instances.start,compute.instances.stop \
  --stage=GA
gcloud projects add-iam-policy-binding finsight-gcp-prod \
  --member="serviceAccount:sa-finsight-gke@finsight-gcp-prod.iam.gserviceaccount.com" \
  --role="projects/finsight-gcp-prod/roles/FinSightVmOperator"
