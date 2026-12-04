terraform {
  required_version = "~> 1.8.0"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.70" }
  }
  backend "s3" {
    bucket         = "org-prod-tfstate-us-east-1"
    key            = "payments/core/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "org-tfstate-locks"
    encrypt        = true
  }
}
