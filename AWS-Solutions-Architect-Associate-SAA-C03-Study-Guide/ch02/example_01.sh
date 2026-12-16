# Create Launch Template with IMDSv2 enforced
aws ec2 create-launch-template \
  --launch-template-name apexpay-api-lt \
  --version-description "v1-imdsv2" \
  --launch-template-data '{
    "ImageId": "ami-0c55b159cbfafe1f0",
    "InstanceType": "c6i.large",
    "MetadataOptions": {
      "HttpTokens": "required",
      "HttpPutResponseHopLimit": 1
    },
    "TagSpecifications": [{
      "ResourceType": "instance",
      "Tags": [{"Key": "Project", "Value": "ApexPay"}]
    }]
  }'
