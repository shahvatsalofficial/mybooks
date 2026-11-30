from pydantic import BaseModel
import yaml

class PartnerConfig(BaseModel):
    partner_id: str
    endpoint_url: str

def load_partner_config(raw_yaml: str) -> PartnerConfig:
    data = yaml.safe_load(raw_yaml)
    if not isinstance(data, dict):
        raise ValueError("Partner config must be a YAML mapping")
    return PartnerConfig.model_validate(data)
