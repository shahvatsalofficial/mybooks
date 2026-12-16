aws iam get-role --role-name FinSightExecutionRole --query "Role.Arn" --output text
aws bedrock list-inference-profiles --region us-east-1 \
  --query "inferenceProfileSummaries[0:2].[inferenceProfileId,status]" --output table
