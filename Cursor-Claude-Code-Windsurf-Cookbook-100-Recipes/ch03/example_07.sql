CREATE TABLE "PromptCache" (
  "id" uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  "tenantId" uuid NOT NULL,
  "promptHash" text NOT NULL,
  "responseText" text NOT NULL,
  "embedding" vector(1536) NOT NULL,
  "createdAt" timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX "PromptCache_embedding_hnsw_idx"
  ON "PromptCache" USING hnsw ("embedding" vector_cosine_ops)
  WITH (m = 16, ef_construction = 64);
