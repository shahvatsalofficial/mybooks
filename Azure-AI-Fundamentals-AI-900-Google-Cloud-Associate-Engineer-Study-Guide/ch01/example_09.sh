USER_ID=$(az ad signed-in-user show --query id -o tsv)
SCOPE=$(az cognitiveservices account show -n cog-finsight-multi-01 -g rg-finsight-ai --query id -o tsv)
az role assignment create --assignee "$USER_ID" --role "Cognitive Services User" --scope "$SCOPE"
