import boto3

agent_rt = boto3.client("bedrock-agent-runtime", region_name="us-east-1")
response = agent_rt.retrieve_and_generate(
    input={"text": "What was the Q3 liquidity reserve requirement?"},
    retrieveAndGenerateConfiguration={
        "type": "KNOWLEDGE_BASE",
        "knowledgeBaseConfiguration": {
            "knowledgeBaseId": "KB9FINSIGHT01",
            "modelArn": "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-haiku-20240307-v1:0",
        },
    },
)
print(response["output"]["text"])
print("Citations:", len(response["citations"]))
