import boto3

comp = boto3.client("comprehend", region_name="us-east-1")
pii = comp.detect_pii_entities(
    Text="Applicant John Doe, SSN 123-45-6789, requested $45,000.",
    LanguageCode="en",
)
for entity in pii["Entities"]:
    print(entity["Type"], round(entity["Score"], 3))
