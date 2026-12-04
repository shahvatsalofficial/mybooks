moved {
  from = aws_db_instance.legacy_orders
  to   = module.orders_db.aws_db_instance.primary
}

resource "aws_db_instance" "primary" {
  identifier          = "orders-${var.environment}"
  engine              = "postgres"
  instance_class      = "db.t4g.medium"
  storage_encrypted   = true
  kms_key_id          = var.kms_key_arn
  deletion_protection = var.environment == "prod"
}
