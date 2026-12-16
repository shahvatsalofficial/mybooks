gcloud compute routers create router-finsight --network=vpc-finsight --region=us-central1
gcloud compute routers nats create nat-finsight \
  --router=router-finsight \
  --region=us-central1 \
  --auto-allocate-nat-external-ips \
  --nat-all-subnet-ip-ranges
gcloud compute firewall-rules create allow-ssh-iap \
  --network=vpc-finsight \
  --allow=tcp:22 \
  --source-ranges=35.235.240.0/20 \
  --target-tags=private-ssh
