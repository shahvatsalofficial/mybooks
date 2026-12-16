CREATE TABLE finsight_ai_db.transactions_silver
WITH (
    format = 'PARQUET',
    parquet_compression = 'SNAPPY',
    partitioned_by = ARRAY['year', 'month'],
    external_location = 's3://finsight-ai-docs-123456789012/silver/transactions/'
) AS
SELECT transaction_id, account_hash, amount_usd, is_fraud, year, month
FROM finsight_ai_db.transactions_bronze
WHERE amount_usd IS NOT NULL;
