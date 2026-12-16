SNAP_ID=$(aws ec2 create-snapshot --volume-id vol-0123456789abcdef0 --description "Cross-AZ move" --query 'SnapshotId' --output text)
aws ec2 wait snapshot-completed --snapshot-ids $SNAP_ID
aws ec2 create-volume --snapshot-id $SNAP_ID --availability-zone us-east-1b --volume-type gp3
