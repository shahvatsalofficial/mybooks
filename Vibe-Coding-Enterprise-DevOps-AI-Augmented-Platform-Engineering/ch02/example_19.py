prod_bundle = [
    {"kind": "Deployment", "metadata": {"name": "billing-api"}, "spec": {"replicas": 3}},
    {"kind": "PodDisruptionBudget", "metadata": {"name": "billing-api"}, "spec": {"minAvailable": 2}},
]
assert verify_prod_topology(prod_bundle) == []
print("PROD_TOPOLOGY_CHECK: PASS")
