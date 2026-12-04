sample_iam = {
    "address": "aws_iam_policy.ai_generated",
    "type": "aws_iam_policy",
    "change": {"after": {"policy": json.dumps({"Statement": [{"Effect": "Allow", "Action": "*", "Resource": "*"}]})}},
}
assert len(check_iam_wildcards(sample_iam)) == 1
