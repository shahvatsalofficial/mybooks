def parse_mem_mi(val: str) -> int:
    if val.endswith("Gi"):
        return int(val[:-2]) * 1024
    return int(val.rstrip("Mi"))


def check_prod_exceeds_dev(dev_dep: dict, prod_dep: dict) -> bool:
    dev_rep = dev_dep.get("spec", {}).get("replicas", 1)
    prod_rep = prod_dep.get("spec", {}).get("replicas", 1)
    dev_mem = parse_mem_mi(dev_dep["spec"]["template"]["spec"]["containers"][0]["resources"]["limits"]["memory"])
    prod_mem = parse_mem_mi(prod_dep["spec"]["template"]["spec"]["containers"][0]["resources"]["limits"]["memory"])
    return prod_rep >= dev_rep and prod_mem >= dev_mem
