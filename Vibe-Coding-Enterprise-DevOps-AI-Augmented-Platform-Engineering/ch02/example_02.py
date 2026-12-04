from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class AdmissionViolation:
    resource: str
    rule: str
    message: str


def check_container_security(pod_name: str, container: dict) -> list[AdmissionViolation]:
    violations: list[AdmissionViolation] = []
    sec = container.get("securityContext") or {}
    cname = container.get("name", "unknown")
    if sec.get("privileged") is True:
        violations.append(AdmissionViolation(f"{pod_name}/{cname}", "NO_PRIVILEGED", "privileged=true forbidden"))
    if sec.get("allowPrivilegeEscalation") is not False:
        violations.append(AdmissionViolation(f"{pod_name}/{cname}", "NO_ESCALATION", "allowPrivilegeEscalation must be false"))
    if sec.get("readOnlyRootFilesystem") is not True:
        violations.append(AdmissionViolation(f"{pod_name}/{cname}", "READONLY_ROOTFS", "readOnlyRootFilesystem must be true"))
    dropped = (sec.get("capabilities") or {}).get("drop") or []
    if "ALL" not in dropped:
        violations.append(AdmissionViolation(f"{pod_name}/{cname}", "DROP_ALL_CAPS", "Must drop ALL capabilities"))
    return violations
