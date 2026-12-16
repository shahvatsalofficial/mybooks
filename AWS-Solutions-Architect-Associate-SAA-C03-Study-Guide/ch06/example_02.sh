aws backup create-backup-vault \
  --backup-vault-name apexpay-immutable-vault \
  --encryption-key-arn arn:aws:kms:us-east-1:123456789012:alias/apexpay-cmk

aws backup put-backup-vault-lock-configuration \
  --backup-vault-name apexpay-immutable-vault \
  --min-retention-days 30 \
  --max-retention-days 2555 \
  --changeable-for-days 3
