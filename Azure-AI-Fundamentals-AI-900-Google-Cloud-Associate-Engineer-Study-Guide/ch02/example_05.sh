az ml compute create \
  --name cpu-dev-01 \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --type amlcompute \
  --size Standard_DS2_v2 \
  --min-instances 0 \
  --max-instances 2 \
  --idle-time-before-scale-down 120
az ml compute show \
  --name cpu-dev-01 \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --query "{name:name, min:scale_settings.min_instances, max:scale_settings.max_instances}"
