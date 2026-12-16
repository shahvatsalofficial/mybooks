aws ec2 create-flow-logs \
  --resource-type VPC \
  --resource-ids vpc-0f1e2d3c4b5a69870 \
  --traffic-type ALL \
  --log-destination-type cloud-watch-logs \
  --log-group-name /apexpay/vpc-flow-logs \
  --deliver-logs-permission-arn arn:aws:iam::123456789012:role/apexpay-flowlogs-role
