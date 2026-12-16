resource "aws_kms_key" "finsight_cmk" {
  description             = "CMK for FinSight AI S3 and Bedrock logs"
  enable_key_rotation     = true
  deletion_window_in_days = 30
}

resource "aws_vpc_endpoint" "bedrock_runtime" {
  vpc_id              = aws_vpc.finsight.id
  service_name        = "com.amazonaws.us-east-1.bedrock-runtime"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = [aws_subnet.private_a.id, aws_subnet.private_b.id]
  security_group_ids  = [aws_security_group.bedrock_vpce.id]
  private_dns_enabled = true
}
