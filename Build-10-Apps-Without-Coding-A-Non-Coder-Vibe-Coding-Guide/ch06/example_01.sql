ALTER TABLE client_invoices ENABLE ROW LEVEL SECURITY;

CREATE POLICY tenant_isolation_select ON client_invoices
  FOR SELECT
  USING (
    tenant_id IN (
      SELECT tenant_id FROM workspace_members
      WHERE user_id = auth.uid()
    )
  );
