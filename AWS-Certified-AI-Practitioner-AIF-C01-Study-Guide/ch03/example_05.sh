aws logs put-data-protection-policy --log-group-identifier "/aws/lambda/finsight-api" \
  --policy-document file://log-pii-policy.json --region us-east-1 --output json
