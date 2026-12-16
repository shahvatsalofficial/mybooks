az ml online-endpoint create \
  --name ep-finsight-risk \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --auth-mode aad_token
az ml online-endpoint update \
  --name ep-finsight-risk \
  --resource-group rg-finsight-ai \
  --workspace-name mlw-finsight-prod \
  --traffic "blue=90 green=10"
