// src/app/api/studio/schedule/route.ts
import { NextResponse } from "next/server";
import { createServerClient } from "@supabase/ssr";
import { cookies } from "next/headers";
import { z } from "zod";

const ScheduleSchema = z.object({
  channel: z.enum(["linkedin", "x", "newsletter"]),
  body: z.string().min(10).max(3000),
  scheduledFor: z.string().datetime({ offset: true }),
});

export async function POST(request: Request) {
  const cookieStore = await cookies();
  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    { cookies: { getAll: () => cookieStore.getAll() } }
  );

  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const parsed = ScheduleSchema.safeParse(await request.json().catch(() => null));
  if (!parsed.success) return NextResponse.json({ error: "Invalid schedule payload" }, { status: 400 });

  const { data, error } = await supabase
    .from("content_queue")
    .insert({
      user_id: user.id,
      channel: parsed.data.channel,
      body: parsed.data.body,
      scheduled_for: parsed.data.scheduledFor,
    })
    .select("id, status, scheduled_for")
    .single();

  if (error) return NextResponse.json({ error: error.message }, { status: 500 });
  return NextResponse.json({ job: data }, { status: 201 });
}
