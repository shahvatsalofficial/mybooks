from typing import Any


def validate_grafana_uids(dashboard: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for panel in dashboard.get("panels", []):
        ds = panel.get("datasource")
        if isinstance(ds, dict):
            uid = str(ds.get("uid", ""))
            if uid and not uid.startswith("${DS_"):
                title = panel.get("title", "untitled")
                errors.append(f"Panel '{title}' hardcodes datasource uid '{uid}'")
    return errors
