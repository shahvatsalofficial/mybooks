aws rds create-db-cluster \
  --db-cluster-identifier apexpay-aurora-pg \
  --engine aurora-postgresql \
  --engine-version 15.4 \
  --master-username apexpay_admin \
  --manage-master-user-password \
  --storage-encrypted \
  --kms-key-id alias/apexpay-cmk
