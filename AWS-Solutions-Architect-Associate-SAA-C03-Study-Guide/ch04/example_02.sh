aws s3api put-bucket-versioning \
  --bucket apexpay-audit-logs-123456789012 \
  --versioning-configuration Status=Enabled

aws s3api get-bucket-versioning --bucket apexpay-audit-logs-123456789012
