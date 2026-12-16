aws athena start-query-execution --region us-east-1 \
  --query-string "SELECT COUNT(*) AS total_rows FROM finsight_ai_db.transactions_silver WHERE year='2026';" \
  --result-configuration "OutputLocation=s3://finsight-ai-docs-123456789012/athena-results/" \
  --output json
