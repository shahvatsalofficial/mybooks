from pydantic import BaseModel, Field
from tool_registry import ToolSpec, ToolRegistry

class SamlHealthArgs(BaseModel):
    domain: str = Field(pattern=r"^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

def check_saml_health(args: SamlHealthArgs) -> dict[str, str]:
    return {"domain": args.domain, "status": "certificate_valid"}

reg = ToolRegistry([
    ToolSpec("check_saml_health", "Check SAML cert health for domain", SamlHealthArgs, check_saml_health)
])
print(reg.schemas()[0]["function"]["name"])
