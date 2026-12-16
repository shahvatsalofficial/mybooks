terraform apply -auto-approve
gcloud container clusters get-credentials gke-finsight-auto --region us-central1
kubectl get nodes
