az cognitiveservices account deployment create \
  --name aoai-finsight-01 \
  --resource-group rg-finsight-ai \
  --deployment-name embed-finsight-01 \
  --model-name text-embedding-3-large \
  --model-version "1" \
  --model-format OpenAI \
  --sku-capacity 20 \
  --sku-name Standard
az cognitiveservices account deployment show \
  --name aoai-finsight-01 \
  --resource-group rg-finsight-ai \
  --deployment-name embed-finsight-01 \
  --query "{name:name, capacity:sku.capacity, state:properties.provisioningState}"
