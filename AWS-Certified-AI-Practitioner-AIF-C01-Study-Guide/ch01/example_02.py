import boto3

client = boto3.client("bedrock-runtime", region_name="us-east-1")
response = client.converse(
    modelId="amazon.titan-text-express-v1",
    messages=[{"role": "user", "content": [{"text": "Define RAG in one sentence."}]}],
    inferenceConfig={"maxTokens": 80, "temperature": 0.2},
)
print(response["output"]["message"]["content"][0]["text"].strip())
print("Tokens used:", response["usage"]["totalTokens"])
