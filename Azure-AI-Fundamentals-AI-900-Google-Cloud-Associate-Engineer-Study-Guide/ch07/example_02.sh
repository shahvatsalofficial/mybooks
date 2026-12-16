az keyvault create \
  --name kv-finsight-cmk-01 \
  --resource-group rg-finsight-ai \
  --location eastus \
  --enable-purge-protection true \
  --retention-days 90
