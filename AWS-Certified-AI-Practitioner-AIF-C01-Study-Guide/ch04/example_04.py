import boto3

rt = boto3.client("bedrock-runtime", region_name="us-east-1")
res = rt.converse(
    modelId="amazon.titan-text-express-v1",
    messages=[{"role": "user", "content": [{"text": "Extract amount as JSON from: Total $450.00. End with END_JSON."}]}],
    inferenceConfig={"maxTokens": 100, "temperature": 0.0, "topP": 0.9, "stopSequences": ["END_JSON"]},
)
print(res["output"]["message"]["content"][0]["text"])
