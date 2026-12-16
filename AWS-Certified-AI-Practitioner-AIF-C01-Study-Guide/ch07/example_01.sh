aws sagemaker list-monitoring-schedules --region us-east-1 \
  --query "MonitoringScheduleSummaries[].[MonitoringScheduleName,MonitoringScheduleStatus]" --output table
