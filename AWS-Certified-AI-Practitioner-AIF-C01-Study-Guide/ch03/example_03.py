import boto3

client = boto3.client("bedrock-runtime", region_name="us-east-1")
res = client.converse(
    modelId="amazon.titan-text-express-v1",
    messages=[{"role": "user", "content": [{"text": "Summarize applicant SSN 123-45-6789."}]}],
    guardrailConfig={"guardrailIdentifier": "gr-9x8k2m4p1q7z", "guardrailVersion": "DRAFT"},
)
print("Stop reason:", res["stopReason"])
print("Output:", res["output"]["message"]["content"][0]["text"])
