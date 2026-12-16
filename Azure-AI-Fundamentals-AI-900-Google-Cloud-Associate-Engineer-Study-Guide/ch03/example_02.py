from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AzureOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
client = AzureOpenAI(
    azure_endpoint="https://aoai-finsight-01.openai.azure.com/",
    azure_ad_token_provider=token_provider,
    api_version="2024-08-01-preview",
)
resp = client.chat.completions.create(
    model="gpt4o-mini-prod",
    temperature=0.0,
    max_tokens=120,
    messages=[
        {"role": "system", "content": "Answer ONLY from Context. Context: Returns allowed within 14 days."},
        {"role": "user", "content": "Do you offer 90-day prepaid returns?"},
    ],
)
print(resp.choices[0].message.content)
