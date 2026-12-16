terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.40"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "apexpay_state" {
  bucket = "apexpay-tf-state-123456789012"
}

resource "aws_s3_bucket_versioning" "apexpay_versioning" {
  bucket = aws_s3_bucket.apexpay_state.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_public_access_block" "apexpay_block" {
  bucket                  = aws_s3_bucket.apexpay_state.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
