az ml online-deployment create \
  --name green \
  --endpoint-name ep-finsight-risk \
  --file deployment-green.yml \
  --all-traffic=false
az ml online-endpoint invoke \
  --name ep-finsight-risk \
  --request-file sample-loan.json \
  --header "azureml-model-deployment: green"
