# Verify S3 Public Access Block & KMS Key Rotation are active
aws s3api get-public-access-block --bucket apexpay-tf-state-123456789012 --query 'PublicAccessBlockConfiguration.BlockPublicAcls'
aws kms get-key-rotation-status --key-id alias/apexpay-cmk --query 'KeyRotationEnabled'
