aws bedrock put-model-invocation-logging-configuration --region us-east-1 \
  --logging-config '{
    "s3Config": {"bucketName": "finsight-ai-audit-logs-123456789012", "keyPrefix": "bedrock-logs/"},
    "textDataDeliveryEnabled": true,
    "imageDataDeliveryEnabled": false
  }'
