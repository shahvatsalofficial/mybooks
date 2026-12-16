-- supabase/migrations/005_rag_support.sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE public.kb_chunks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  doc_title TEXT NOT NULL,
  source_url TEXT NOT NULL,
  content TEXT NOT NULL,
  embedding VECTOR(1536) NOT NULL
);

CREATE TABLE public.support_tickets (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email TEXT NOT NULL,
  question TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'escalated',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE OR REPLACE FUNCTION public.match_kb_chunks(
  query_embedding VECTOR(1536),
  match_threshold FLOAT DEFAULT 0.75,
  match_count INT DEFAULT 3
)
RETURNS TABLE (id UUID, doc_title TEXT, source_url TEXT, content TEXT, similarity FLOAT)
LANGUAGE sql STABLE AS $$
  SELECT id, doc_title, source_url, content,
         1 - (embedding <=> query_embedding) AS similarity
  FROM public.kb_chunks
  WHERE 1 - (embedding <=> query_embedding) >= match_threshold
  ORDER BY embedding <=> query_embedding
  LIMIT match_count;
$$;

CREATE INDEX idx_kb_chunks_embedding_hnsw
  ON public.kb_chunks USING hnsw (embedding vector_cosine_ops);
