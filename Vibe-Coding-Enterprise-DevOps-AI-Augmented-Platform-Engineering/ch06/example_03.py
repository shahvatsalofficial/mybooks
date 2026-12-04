print(validate_triage_command("kubectl logs deploy/checkout-api --tail=50"))
print(validate_triage_command("kubectl delete pod checkout-api-7f9b --force"))
print(validate_triage_command("helm rollback checkout 12 --force"))
