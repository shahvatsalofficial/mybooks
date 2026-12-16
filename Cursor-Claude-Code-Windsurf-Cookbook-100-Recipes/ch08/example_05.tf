# deploy/terraform/oidc_and_dlq_alarm.tf
resource "aws_iam_role" "github_deploy" {
  name = "github-pulseledger-deploy"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Federated = aws_iam_openid_connect_provider.github.arn }
      Action    = "sts:AssumeRoleWithWebIdentity"
      Condition = {
        StringEquals = {
          "token.actions.githubusercontent.com:aud" = "sts.amazonaws.com"
          "token.actions.githubusercontent.com:sub" = "repo:pulseledger/platform:ref:refs/heads/main"
        }
      }
    }]
  })
}

resource "aws_cloudwatch_metric_alarm" "webhook_dlq_non_empty" {
  alarm_name          = "pulseledger-webhook-dlq-messages"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = 1
  metric_name         = "ApproximateNumberOfMessagesVisible"
  namespace           = "AWS/SQS"
  period              = 60
  statistic           = "Sum"
  threshold           = 0
  dimensions          = { QueueName = "pulseledger-webhook-dlq" }
}
