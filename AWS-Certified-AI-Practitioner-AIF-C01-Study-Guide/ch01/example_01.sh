aws sts get-caller-identity --output json
aws bedrock list-foundation-models --region us-east-1 \
  --query "modelSummaries[0:3].[modelId,providerName]" --output table
