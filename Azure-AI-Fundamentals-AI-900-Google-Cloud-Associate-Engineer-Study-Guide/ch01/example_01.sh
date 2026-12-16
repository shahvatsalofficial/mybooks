az group create --name rg-finsight-ai --location eastus
az cognitiveservices account create \
  --name cog-finsight-lang-01 \
  --resource-group rg-finsight-ai \
  --kind TextAnalytics \
  --sku F0 \
  --location eastus \
  --yes
