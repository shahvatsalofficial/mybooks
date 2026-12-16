aws bedrock list-guardrails --region us-east-1 \
  --query "guardrails[].[id,name,status]" --output table
