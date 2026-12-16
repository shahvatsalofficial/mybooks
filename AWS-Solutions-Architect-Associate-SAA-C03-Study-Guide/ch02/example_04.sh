aws ecs register-task-definition \
  --family apexpay-reconcile \
  --requires-compatibilities FARGATE \
  --network-mode awsvpc \
  --cpu 512 --memory 1024 \
  --container-definitions '[{"name":"worker","image":"123456789012.dkr.ecr.us-east-1.amazonaws.com/apexpay:latest","essential":true}]'
