aws cloudwatch put-metric-alarm --region us-east-1 \
  --alarm-name "FinSight-Bedrock-Throttles" \
  --namespace "AWS/Bedrock" \
  --metric-name "InvocationThrottles" \
  --statistic Sum --period 300 --evaluation-periods 1 \
  --threshold 5 --comparison-operator GreaterThanOrEqualToThreshold \
  --alarm-actions "arn:aws:sns:us-east-1:123456789012:finsight-ops-alerts"
