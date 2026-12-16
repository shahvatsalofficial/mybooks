kubectl argo rollouts abort pulseledger-gateway -n prod
kubectl argo rollouts undo pulseledger-gateway -n prod --to-revision=42
