az ml online-endpoint update \
  --name ep-finsight-risk \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --traffic "blue=0 green=100"
az ml online-deployment delete \
  --name blue \
  --endpoint-name ep-finsight-risk \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --yes
