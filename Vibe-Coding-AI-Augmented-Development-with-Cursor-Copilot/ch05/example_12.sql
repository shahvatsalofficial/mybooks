SELECT
  COALESCE(COUNT(*), 0) AS row_count,
  COALESCE(SUM(cents), 0) AS total_cents
FROM tasks
WHERE status = 'paid';
