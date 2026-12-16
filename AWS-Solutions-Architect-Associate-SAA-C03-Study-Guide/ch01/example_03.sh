terraform init -no-color
terraform apply -auto-approve -no-color
aws s3api get-public-access-block --bucket apexpay-tf-state-123456789012
