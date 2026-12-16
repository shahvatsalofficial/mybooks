aws bedrock create-guardrail --region us-east-1 \
  --name "finsight-compliance-guardrail" \
  --blocked-input-messaging "Request blocked by FinSight compliance policy." \
  --blocked-outputs-messaging "Response blocked by FinSight compliance policy." \
  --sensitive-information-policy-config '{"piiEntitiesConfig":[{"type":"US_SOCIAL_SECURITY_NUMBER","action":"ANONYMIZE"}]}' \
  --topic-policy-config '{"topicsConfig":[{"name":"PersonalInvestmentAdvice","definition":"Recommending specific stocks or securities to buy or sell.","type":"DENY"}]}'
