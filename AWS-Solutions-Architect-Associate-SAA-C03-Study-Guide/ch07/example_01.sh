# Create KMS CMK and enable automatic annual rotation
KEY_ID=$(aws kms create-key --description "ApexPay Transaction CMK" --query 'KeyMetadata.KeyId' --output text)
aws kms enable-key-rotation --key-id $KEY_ID
aws kms create-alias --alias-name alias/apexpay-cmk --target-key-id $KEY_ID

# Create Secret in Secrets Manager
aws secretsmanager create-secret \
  --name apexpay/prod/rds-credentials \
  --kms-key-id alias/apexpay-cmk \
  --secret-string '{"username":"apexpay_admin","password":"UseGeneratedPassword99!"}'
