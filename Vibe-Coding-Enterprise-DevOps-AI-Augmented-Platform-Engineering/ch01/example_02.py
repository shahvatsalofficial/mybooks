from dataclasses import dataclass
import json
from pathlib import Path

REQUIRED_TAGS = frozenset({"Owner", "Environment", "CostCenter"})
ENCRYPTED_TYPES = frozenset({"aws_db_instance", "aws_s3_bucket", "aws_ebs_volume"})


@dataclass(frozen=True)
class PolicyFinding:
    address: str
    severity: str
    rule: str
    detail: str
