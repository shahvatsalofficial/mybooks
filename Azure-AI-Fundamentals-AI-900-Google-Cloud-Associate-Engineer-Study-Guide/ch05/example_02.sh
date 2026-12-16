bq query --use_legacy_sql=false '
SELECT precision, recall, f1_score, roc_auc
FROM ML.EVALUATE(MODEL `finsight_gcp_prod.finsight_ml.churn_clf`);'
