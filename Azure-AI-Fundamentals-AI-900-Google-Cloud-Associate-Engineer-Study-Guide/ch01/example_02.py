import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

client = TextAnalyticsClient(
    endpoint=os.environ["AZURE_LANG_ENDPOINT"],
    credential=AzureKeyCredential(os.environ["AZURE_LANG_KEY"]),
)
docs = ["Great, another hidden fee! The mobile app is fast though."]
res = client.analyze_sentiment(docs, show_opinion_mining=True)[0]
print(f"Doc sentiment: {res.sentiment} (neg={res.confidence_scores.negative:.2f})")
for s in res.sentences:
    print(f"  Sentence: {s.sentiment} -> {s.text}")
