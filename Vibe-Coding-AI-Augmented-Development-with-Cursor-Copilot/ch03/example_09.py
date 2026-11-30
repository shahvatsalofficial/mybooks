import csv
import io
from uuid import UUID

def export_tenant_csv(rows: list[tuple[UUID, str, str]], tenant_id: UUID) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["invoice_id", "tenant_id", "customer_name"])
    for inv_id, row_tenant, name in rows:
        if row_tenant != str(tenant_id):
            continue
        safe_name = f"'{name}" if name.startswith(("=", "+", "-", "@")) else name
        writer.writerow([str(inv_id), row_tenant, safe_name])
    return buf.getvalue()
