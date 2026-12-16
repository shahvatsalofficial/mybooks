gcloud billing budgets create \
  --billing-account=01A2B3-C4D5E6-F7G8H9 \
  --display-name="FinSight-Monthly-Guardrail" \
  --budget-amount=1500USD \
  --threshold-rule=percent=0.5 \
  --threshold-rule=percent=0.9 \
  --threshold-rule=percent=1.0
