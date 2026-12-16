# Create DLQ FIFO
DLQ_URL=$(aws sqs create-queue --queue-name apexpay-payments-dlq.fifo \
  --attributes FifoQueue=true,ContentBasedDeduplication=true \
  --query 'QueueUrl' --output text)
DLQ_ARN=$(aws sqs get-queue-attributes --queue-url $DLQ_URL --attribute-names QueueArn --query 'Attributes.QueueArn' --output text)

# Create Main FIFO Queue with Redrive Policy (maxReceiveCount=3)
aws sqs create-queue --queue-name apexpay-payments.fifo \
  --attributes "{\"FifoQueue\":\"true\",\"ContentBasedDeduplication\":\"true\",\"RedrivePolicy\":\"{\\\"deadLetterTargetArn\\\":\\\"$DLQ_ARN\\\",\\\"maxReceiveCount\\\":\\\"3\\\"}\"}"
