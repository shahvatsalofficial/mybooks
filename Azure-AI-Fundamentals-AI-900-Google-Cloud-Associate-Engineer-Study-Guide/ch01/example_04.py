import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

client = TextAnalyticsClient(
    endpoint=os.environ["AZURE_MULTI_ENDPOINT"],
    credential=AzureKeyCredential(os.environ["AZURE_MULTI_KEY"]),
)
msg = ["Contact Priya Nair at priya.nair@example.com or 555-019-2834."]
result = client.recognize_pii_entities(msg, domain_filter="phi")[0]
print("Redacted:", result.redacted_text)
for entity in result.entities:
    print(f"  Entity: {entity.category} | Confidence: {entity.confidence_score:.2f}")
