aws s3api put-bucket-lifecycle-configuration \
  --bucket apexpay-audit-logs-123456789012 \
  --lifecycle-configuration '{
    "Rules": [
      {
        "ID": "ApexPayAuditTiering",
        "Status": "Enabled",
        "Filter": {"Prefix": "transactions/"},
        "Transitions": [
          {"Days": 30, "StorageClass": "GLACIER_IR"},
          {"Days": 120, "StorageClass": "DEEP_ARCHIVE"}
        ],
        "Expiration": {"Days": 2555}
      }
    ]
  }'

aws s3api get-bucket-lifecycle-configuration --bucket apexpay-audit-logs-123456789012
