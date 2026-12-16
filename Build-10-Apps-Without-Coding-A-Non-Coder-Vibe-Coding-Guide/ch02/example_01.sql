-- supabase/migrations/001_saas_dashboard.sql
CREATE TABLE public.workspace_items (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  title TEXT NOT NULL CHECK (char_length(title) BETWEEN 2 AND 140),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'paused', 'done')),
  monthly_value_cents INTEGER NOT NULL DEFAULT 0 CHECK (monthly_value_cents >= 0),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

ALTER TABLE public.workspace_items ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users read own items" ON public.workspace_items
  FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users insert own items" ON public.workspace_items
  FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users update own items" ON public.workspace_items
  FOR UPDATE USING (auth.uid() = user_id) WITH CHECK (auth.uid() = user_id);
