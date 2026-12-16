// scripts/seed-kb.mjs
import { createClient } from "@supabase/supabase-js";
import { chunkDocument } from "../src/lib/chunk-text.js";

const admin = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL, process.env.SUPABASE_SERVICE_ROLE_KEY);

export async function seedArticle(docTitle, sourceUrl, fullText) {
  const chunks = chunkDocument(fullText, 250, 40);
  for (const content of chunks) {
    const res = await fetch("https://api.openai.com/v1/embeddings", {
      method: "POST",
      headers: { Authorization: `Bearer ${process.env.OPENAI_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({ model: "text-embedding-3-small", input: content }),
    });
    const json = await res.json();
    await admin.from("kb_chunks").insert({
      doc_title: docTitle,
      source_url: sourceUrl,
      content,
      embedding: json.data[0].embedding,
    });
  }
  console.log(`Seeded ${chunks.length} chunks for ${docTitle}`);
}
