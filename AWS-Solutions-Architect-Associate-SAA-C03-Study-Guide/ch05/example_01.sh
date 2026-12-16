aws dynamodb create-table \
  --table-name apexpay-transactions \
  --attribute-definitions \
    AttributeName=transaction_id,AttributeType=S \
    AttributeName=created_at,AttributeType=S \
  --key-schema \
    AttributeName=transaction_id,KeyType=HASH \
    AttributeName=created_at,KeyType=RANGE \
  --billing-mode PAY_PER_REQUEST

aws dynamodb update-continuous-backups \
  --table-name apexpay-transactions \
  --point-in-time-recovery-specification PointInTimeRecoveryEnabled=true
