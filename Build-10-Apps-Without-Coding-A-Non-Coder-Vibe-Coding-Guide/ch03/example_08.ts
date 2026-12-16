// src/app/api/bookings/cancel/route.ts
import { NextResponse } from "next/server";
import { createClient } from "@supabase/supabase-js";
import { z } from "zod";

const CancelSchema = z.object({ bookingId: z.string().uuid(), clientEmail: z.string().email() });

export async function POST(request: Request) {
  const parsed = CancelSchema.safeParse(await request.json().catch(() => null));
  if (!parsed.success) return NextResponse.json({ error: "Invalid cancel payload" }, { status: 400 });

  const admin = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_ROLE_KEY!
  );
  const { data, error } = await admin
    .from("bookings")
    .update({ status: "cancelled" })
    .eq("id", parsed.data.bookingId)
    .eq("client_email", parsed.data.clientEmail)
    .select("id, status")
    .single();

  if (error || !data) return NextResponse.json({ error: "Booking not found" }, { status: 404 });
  return NextResponse.json({ cancelled: data });
}
