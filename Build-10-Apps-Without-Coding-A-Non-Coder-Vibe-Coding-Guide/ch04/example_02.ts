// src/app/api/support/ask/route.ts
import { NextResponse } from "next/server";
import { createClient } from "@supabase/supabase-js";
import { z } from "zod";

const AskSchema = z.object({
  email: z.string().email(),
  question: z.string().min(6).max(600),
});

export async function POST(request: Request) {
  const parsed = AskSchema.safeParse(await request.json().catch(() => null));
  if (!parsed.success) return NextResponse.json({ error: "Invalid question" }, { status: 400 });

  const admin = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_ROLE_KEY!
  );

  const queryEmbedding = await createEmbedding(parsed.data.question);

  const { data: matches } = await admin.rpc("match_kb_chunks", {
    query_embedding: queryEmbedding,
    match_threshold: 0.75,
    match_count: 3,
  });

  if (!matches || matches.length === 0) {
    const { data: ticket } = await admin
      .from("support_tickets")
      .insert({ email: parsed.data.email, question: parsed.data.question, status: "escalated" })
      .select("id")
      .single();
    return NextResponse.json({
      mode: "escalated",
      ticketId: ticket?.id,
      answer: "I do not have a verified policy article for this question. A specialist ticket has been opened.",
      citations: [],
    });
  }

  return NextResponse.json({
    mode: "cited",
    answer: await generateGroundedAnswer(parsed.data.question, matches),
    citations: matches.map((m: { doc_title: string; source_url: string }) => ({
      title: m.doc_title,
      url: m.source_url,
    })),
  });
}
