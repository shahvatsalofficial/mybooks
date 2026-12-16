resource "aws_s3_bucket" "finsight_docs" {
  bucket = "finsight-ai-docs-123456789012"
}

resource "aws_s3_bucket_public_access_block" "finsight_block" {
  bucket                  = aws_s3_bucket.finsight_docs.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
