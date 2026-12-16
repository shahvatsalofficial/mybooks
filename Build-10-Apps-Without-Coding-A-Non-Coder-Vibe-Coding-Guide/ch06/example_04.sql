CREATE OR REPLACE FUNCTION transition_expense(
  p_expense_id uuid, p_next_status text, p_actor_id uuid, p_reason text DEFAULT NULL
) RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER AS $$
DECLARE v_before expense_requests%ROWTYPE; v_after expense_requests%ROWTYPE;
BEGIN
  SELECT * INTO v_before FROM expense_requests WHERE id = p_expense_id FOR UPDATE;
  UPDATE expense_requests
    SET status = p_next_status, approver_id = p_actor_id,
        rejection_reason = p_reason, updated_at = now()
    WHERE id = p_expense_id RETURNING * INTO v_after;
  INSERT INTO audit_logs (tenant_id, actor_id, action, before_state, after_state)
    VALUES (v_before.tenant_id, p_actor_id, 'EXPENSE_' || p_next_status,
            to_jsonb(v_before), to_jsonb(v_after));
  RETURN to_jsonb(v_after);
END; $$;
