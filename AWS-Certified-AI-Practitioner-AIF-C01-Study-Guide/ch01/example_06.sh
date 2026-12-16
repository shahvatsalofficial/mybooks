aws bedrock list-foundation-models --region us-east-1 \
  --by-inference-type ON_DEMAND \
  --query "modelSummaries[].[modelId,outputModalities]" --output table
