ALTER TABLE audit_logs ENABLE ROW LEVEL SECURITY;
CREATE POLICY audit_select_own ON audit_logs FOR SELECT
  USING (tenant_id IN (SELECT tenant_id FROM workspace_members WHERE user_id = auth.uid()));
CREATE POLICY audit_insert_auth ON audit_logs FOR INSERT
  WITH CHECK (auth.uid() = actor_id);
