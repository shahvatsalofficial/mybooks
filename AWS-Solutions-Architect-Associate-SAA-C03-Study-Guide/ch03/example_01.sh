# Create VPC and enable DNS hostnames
VPC_ID=$(aws ec2 create-vpc --cidr-block 10.20.0.0/16 --query 'Vpc.VpcId' --output text)
aws ec2 modify-vpc-attribute --vpc-id $VPC_ID --enable-dns-hostnames

# Create Public and Private Subnets in us-east-1a and us-east-1b
PUB_A=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.20.1.0/24 --availability-zone us-east-1a --query 'Subnet.SubnetId' --output text)
PRIV_A=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.20.11.0/24 --availability-zone us-east-1a --query 'Subnet.SubnetId' --output text)
PUB_B=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.20.2.0/24 --availability-zone us-east-1b --query 'Subnet.SubnetId' --output text)
PRIV_B=$(aws ec2 create-subnet --vpc-id $VPC_ID --cidr-block 10.20.12.0/24 --availability-zone us-east-1b --query 'Subnet.SubnetId' --output text)

echo "VPC=$VPC_ID PUB_A=$PUB_A PRIV_A=$PRIV_A PUB_B=$PUB_B PRIV_B=$PRIV_B"
