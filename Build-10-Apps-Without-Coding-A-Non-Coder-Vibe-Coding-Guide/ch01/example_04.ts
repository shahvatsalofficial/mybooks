// src/app/api/waitlist/route.ts
import { NextResponse } from "next/server";
import { z } from "zod";

const EntrySchema = z.object({
  email: z.string().email().max(120),
  useCase: z.string().min(5).max(240),
});

const memoryStore: Array<{ email: string; useCase: string; createdAt: string }> = [];

export async function POST(request: Request) {
  const body = await request.json().catch(() => null);
  const parsed = EntrySchema.safeParse(body);
  if (!parsed.success) {
    return NextResponse.json({ error: "Invalid email or use-case length" }, { status: 400 });
  }
  const record = { ...parsed.data, createdAt: new Date().toISOString() };
  memoryStore.push(record);
  return NextResponse.json({ status: "joined", count: memoryStore.length }, { status: 201 });
}
