aws bedrock-agent-runtime retrieve --region us-east-1 \
  --knowledge-base-id KB9FINSIGHT01 \
  --retrieval-query '{"text":"liquidity reserve"}' \
  --retrieval-configuration '{"vectorSearchConfiguration":{"numberOfResults":3}}'
