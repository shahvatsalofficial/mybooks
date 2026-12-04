def verify_prod_topology(resources: list[dict]) -> list[str]:
    errors: list[str] = []
    pdbs = {r["metadata"]["name"] for r in resources if r.get("kind") == "PodDisruptionBudget"}
    for r in resources:
        if r.get("kind") == "Deployment":
            name = r["metadata"]["name"]
            replicas = r.get("spec", {}).get("replicas", 1)
            if replicas < 3:
                errors.append(f"{name}: prod replicas ({replicas}) must be >= 3")
            if name not in pdbs:
                errors.append(f"{name}: missing matching PodDisruptionBudget")
    return errors
