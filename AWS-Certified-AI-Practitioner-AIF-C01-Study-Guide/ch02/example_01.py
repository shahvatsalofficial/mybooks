import boto3

textract = boto3.client("textract", region_name="us-east-1")
response = textract.detect_document_text(
    Document={"S3Object": {"Bucket": "finsight-ai-docs-123456789012", "Name": "invoice_01.png"}}
)
lines = [b["Text"] for b in response["Blocks"] if b["BlockType"] == "LINE"]
print(f"Extracted {len(lines)} lines. First line: {lines[0]}")
