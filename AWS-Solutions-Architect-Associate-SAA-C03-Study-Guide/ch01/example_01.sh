# Step 1: Verify AWS CLI identity and region
aws sts get-caller-identity --output json
aws configure get region
