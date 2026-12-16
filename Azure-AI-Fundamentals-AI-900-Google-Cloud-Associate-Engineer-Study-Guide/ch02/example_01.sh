az extension add --name ml --version 2.29.0 --yes
az ml workspace create \
  --name mlw-finsight-prod \
  --resource-group rg-finsight-ai \
  --location eastus
az ml compute create \
  --name cpu-cluster-ds3 \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --type amlcompute \
  --size Standard_DS3_v2 \
  --min-instances 0 \
  --max-instances 4
