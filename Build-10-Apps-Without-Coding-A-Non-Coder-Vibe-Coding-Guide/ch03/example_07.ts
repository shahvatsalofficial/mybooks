// src/app/api/bookings/route.ts
import { NextResponse } from "next/server";
import { createClient } from "@supabase/supabase-js";
import { z } from "zod";

const BookingSchema = z.object({
  hostId: z.string().uuid(),
  clientEmail: z.string().email(),
  clientTimezone: z.string().min(3).max(64),
  slotStartUtc: z.string().datetime({ offset: true }),
});

export async function POST(request: Request) {
  const parsed = BookingSchema.safeParse(await request.json().catch(() => null));
  if (!parsed.success) return NextResponse.json({ error: "Invalid booking request" }, { status: 400 });

  const admin = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_ROLE_KEY!
  );

  const { data, error } = await admin
    .from("bookings")
    .insert({
      host_id: parsed.data.hostId,
      client_email: parsed.data.clientEmail,
      client_timezone: parsed.data.clientTimezone,
      slot_start_utc: parsed.data.slotStartUtc,
    })
    .select("id, slot_start_utc, status")
    .single();

  if (error?.code === "23505") {
    return NextResponse.json({ error: "This time slot was just booked. Please pick another." }, { status: 409 });
  }
  if (error) return NextResponse.json({ error: error.message }, { status: 500 });

  return NextResponse.json({ booking: data }, { status: 201 });
}
