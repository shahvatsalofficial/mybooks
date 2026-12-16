resource "aws_vpc_endpoint" "apexpay_s3" {
  vpc_id            = aws_vpc.apexpay.id
  service_name      = "com.amazonaws.us-east-1.s3"
  vpc_endpoint_type = "Gateway"
  route_table_ids   = [aws_route_table.private_a.id, aws_route_table.private_b.id]
}
