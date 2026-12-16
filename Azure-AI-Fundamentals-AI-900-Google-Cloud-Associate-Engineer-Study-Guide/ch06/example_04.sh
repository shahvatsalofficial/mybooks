az network vnet list -g rg-finsight-ai --query "[].{name:name, space:addressSpace.addressPrefixes}" -o table
gcloud compute networks subnets list --network=vpc-finsight --format="table(name,region,ipCidrRange)"
