gcloud services enable bigquery.googleapis.com aiplatform.googleapis.com documentai.googleapis.com
bq mk --dataset --location=US finsight_gcp_prod:finsight_ml
bq query --use_legacy_sql=false '
CREATE OR REPLACE MODEL `finsight_gcp_prod.finsight_ml.churn_clf`
OPTIONS(
  model_type="LOGISTIC_REG",
  input_label_cols=["churned"],
  auto_class_weights=TRUE
) AS
SELECT tenure_months, monthly_spend_usd, support_tickets_90d, churned
FROM `finsight_gcp_prod.finsight_ml.customer_features`;'
