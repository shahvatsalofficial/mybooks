aws s3api put-bucket-tagging \
  --bucket apexpay-tf-state-123456789012 \
  --tagging 'TagSet=[{Key=Project,Value=ApexPay},{Key=Environment,Value=Prod},{Key=CostCenter,Value=CC-401}]'

aws s3api get-bucket-tagging --bucket apexpay-tf-state-123456789012
