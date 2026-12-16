aws autoscaling put-scaling-policy \
  --auto-scaling-group-name apexpay-api-asg \
  --policy-name apexpay-cpu-target-60 \
  --policy-type TargetTrackingScaling \
  --target-tracking-configuration '{
    "PredefinedMetricSpecification": {
      "PredefinedMetricType": "ASGAverageCPUUtilization"
    },
    "TargetValue": 60.0
  }'
