aws bedrock list-foundation-models --region us-east-1 --by-output-modality TEXT \
  --query "length(modelSummaries)" --output text
