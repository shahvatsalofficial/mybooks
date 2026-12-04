bad_policy = json.dumps({
    "Version": "2012-10-17",
    "Statement": [{"Effect": "Allow", "Action": ["s3:*", "iam:PassRole"], "Resource": "*"}],
})
good_policy = json.dumps({
    "Version": "2012-10-17",
    "Statement": [{
        "Effect": "Allow",
        "Action": ["s3:GetObject"],
        "Resource": "arn:aws:s3:::prod-audit-logs/ingest/*",
        "Condition": {"Bool": {"aws:SecureTransport": "true"}},
    }],
})
print("Bad:", audit_iam_policy(bad_policy))
print("Good:", audit_iam_policy(good_policy))
