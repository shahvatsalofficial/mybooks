bq update --time_partitioning_field=event_date --require_partition_filter=true \
  finsight_gcp_prod:finsight_ml.customer_features
