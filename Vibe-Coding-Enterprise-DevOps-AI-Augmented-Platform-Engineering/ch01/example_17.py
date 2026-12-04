import json


def verify_data_layer(plan_json: str) -> tuple[bool, list[str]]:
    data = json.loads(plan_json)
    errors: list[str] = []
    for rc in data.get("resource_changes", []):
        after = rc.get("change", {}).get("after") or {}
        if rc.get("type") == "aws_db_instance":
            if not after.get("storage_encrypted"):
                errors.append(f"{rc['address']}: storage_encrypted must be true")
            if after.get("deletion_protection") is not True:
                errors.append(f"{rc['address']}: deletion_protection must be true")
    return (len(errors) == 0, errors)
