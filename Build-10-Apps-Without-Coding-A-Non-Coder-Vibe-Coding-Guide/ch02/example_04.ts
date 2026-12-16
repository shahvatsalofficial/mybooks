// src/app/api/studio/dispatch/route.ts
import { NextResponse } from "next/server";
import { createClient } from "@supabase/supabase-js";

export async function POST(request: Request) {
  const authHeader = request.headers.get("authorization");
  if (authHeader !== `Bearer ${process.env.CRON_SECRET}`) {
    return NextResponse.json({ error: "Forbidden" }, { status: 403 });
  }

  const admin = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_ROLE_KEY!
  );

  const nowIso = new Date().toISOString();
  const { data: dueJobs, error } = await admin
    .from("content_queue")
    .update({ status: "processing" })
    .eq("status", "queued")
    .lte("scheduled_for", nowIso)
    .select("id, channel, body, attempts");

  if (error) return NextResponse.json({ error: error.message }, { status: 500 });

  const results = [];
  for (const job of dueJobs ?? []) {
    await admin
      .from("content_queue")
      .update({ status: "published", published_at: new Date().toISOString() })
      .eq("id", job.id);
    results.push({ id: job.id, channel: job.channel, status: "published" });
  }

  return NextResponse.json({ processed: results.length, results });
}
