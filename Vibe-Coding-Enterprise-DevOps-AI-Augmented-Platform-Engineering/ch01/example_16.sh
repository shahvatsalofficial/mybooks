tofu init -backend=false
tofu validate
tofu plan -out=tfplan
tofu show -json tfplan > plan.json
python iac_gate.py plan.json
