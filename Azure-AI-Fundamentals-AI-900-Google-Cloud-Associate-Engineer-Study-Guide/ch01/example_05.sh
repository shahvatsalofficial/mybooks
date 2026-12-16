az cognitiveservices account update \
  --name cog-finsight-multi-01 \
  --resource-group rg-finsight-ai \
  --custom-domain finsight-ai-prod
az resource update \
  --ids $(az cognitiveservices account show -n cog-finsight-multi-01 -g rg-finsight-ai --query id -o tsv) \
  --set properties.disableLocalAuth=true
