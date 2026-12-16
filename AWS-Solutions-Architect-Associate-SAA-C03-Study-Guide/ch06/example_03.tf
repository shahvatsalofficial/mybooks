resource "aws_route53_record" "apexpay_primary" {
  zone_id         = aws_route53_zone.apexpay.zone_id
  name            = "api.apexpay.example.com"
  type            = "A"
  set_identifier  = "us-east-1-primary"
  health_check_id = aws_route53_health_check.primary.id

  failover_routing_policy {
    type = "PRIMARY"
  }

  alias {
    name                   = aws_lb.primary_alb.dns_name
    zone_id                = aws_lb.primary_alb.zone_id
    evaluate_target_health = true
  }
}
