import vertexai
from vertexai.generative_models import GenerativeModel, GenerationConfig

vertexai.init(project="finsight-gcp-prod", location="us-central1")
model = GenerativeModel("gemini-1.5-flash-002")
config = GenerationConfig(temperature=0.0, max_output_tokens=150)
response = model.generate_content(
    "Summarize in two bullets: BQML roc_auc=0.914, 12 invoices flagged for review.",
    generation_config=config,
)
print(response.text)
