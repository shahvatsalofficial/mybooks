import boto3

def get_labels(bucket: str, key: str) -> list[str]:
    rek = boto3.client("rekognition", region_name="us-east-1")
    res = rek.detect_labels(
        Image={"S3Object": {"Bucket": bucket, "Name": key}},
        MaxLabels=5,
        MinConfidence=85.0,
    )
    return [lbl["Name"] for lbl in res["Labels"]]
