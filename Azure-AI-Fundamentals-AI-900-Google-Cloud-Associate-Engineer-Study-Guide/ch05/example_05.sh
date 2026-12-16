bq query --use_legacy_sql=false '
SELECT predicted_churned, predicted_churned_probs
FROM ML.PREDICT(
  MODEL `finsight_gcp_prod.finsight_ml.churn_clf`,
  (SELECT 6 AS tenure_months, 120.0 AS monthly_spend_usd, 4 AS support_tickets_90d)
);'
