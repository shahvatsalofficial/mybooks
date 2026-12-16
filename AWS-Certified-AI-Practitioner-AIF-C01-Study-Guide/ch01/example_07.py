import boto3
from botocore.config import Config

cfg = Config(retries={"max_attempts": 3, "mode": "adaptive"})
client = boto3.client("bedrock-runtime", region_name="us-east-1", config=cfg)
prompts = ["Define supervised learning.", "Define RAG.", "Define IAM role."]
total_tokens = 0
for p in prompts:
    res = client.converse(
        modelId="amazon.titan-text-express-v1",
        messages=[{"role": "user", "content": [{"text": p}]}],
        inferenceConfig={"maxTokens": 60, "temperature": 0.1},
    )
    total_tokens += res["usage"]["totalTokens"]
print(f"Cumulative tokens: {total_tokens}")
