# remediated_yaml_loader.py
import yaml

def parse_tenant_config(raw_yaml: str) -> dict[str, object]:
    data = yaml.safe_load(raw_yaml)
    if not isinstance(data, dict):
        raise ValueError("Tenant config root must be a YAML mapping")
    return data
