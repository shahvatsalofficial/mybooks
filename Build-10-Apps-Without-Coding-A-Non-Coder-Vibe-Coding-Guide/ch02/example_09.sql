CREATE POLICY "Users delete own items" ON public.workspace_items
  FOR DELETE USING (auth.uid() = user_id);
