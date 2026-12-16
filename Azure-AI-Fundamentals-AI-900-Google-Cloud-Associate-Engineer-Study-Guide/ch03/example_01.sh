az cognitiveservices account create \
  --name aoai-finsight-01 \
  --resource-group rg-finsight-ai \
  --kind OpenAI \
  --sku S0 \
  --location eastus \
  --custom-domain aoai-finsight-01 \
  --yes
az cognitiveservices account deployment create \
  --name aoai-finsight-01 \
  --resource-group rg-finsight-ai \
  --deployment-name gpt4o-mini-prod \
  --model-name gpt-4o-mini \
  --model-version "2024-07-18" \
  --model-format OpenAI \
  --sku-capacity 10 \
  --sku-name Standard
