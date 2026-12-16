resource "aws_budgets_budget" "finsight_ai_monthly" {
  name         = "finsight-ai-monthly-cap"
  budget_type  = "COST"
  limit_amount = "200"
  limit_unit   = "USD"
  time_unit    = "MONTHLY"

  notification {
    comparison_operator        = "GREATER_THAN"
    threshold                  = 80
    threshold_type             = "PERCENTAGE"
    notification_type          = "FORECASTED"
    subscriber_email_addresses = ["ai-ops@example.com"]
  }
}
