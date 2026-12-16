import boto3

rt = boto3.client("bedrock-runtime", region_name="us-east-1")
res = rt.apply_guardrail(
    guardrailIdentifier="gr-9x8k2m4p1q7z",
    guardrailVersion="1",
    source="INPUT",
    content=[{"text": {"text": "Contact me at test@example.com"}}],
)
print(res["action"], res["outputs"])
