import boto3

rt = boto3.client("bedrock-runtime", region_name="us-east-1")

def route_and_invoke(query: str, is_complex: bool) -> str:
    model_id = (
        "anthropic.claude-3-5-sonnet-20240620-v1:0"
        if is_complex
        else "anthropic.claude-3-haiku-20240307-v1:0"
    )
    res = rt.converse(
        modelId=model_id,
        messages=[{"role": "user", "content": [{"text": query}]}],
        inferenceConfig={"maxTokens": 256, "temperature": 0.1},
    )
    return res["output"]["message"]["content"][0]["text"]
