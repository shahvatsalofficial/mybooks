variable "environment" {
  type = string
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

resource "aws_s3_bucket" "this" {
  bucket = "${var.org_prefix}-${var.environment}-${var.bucket_name}"
  tags   = merge(var.common_tags, { Environment = var.environment })
}
