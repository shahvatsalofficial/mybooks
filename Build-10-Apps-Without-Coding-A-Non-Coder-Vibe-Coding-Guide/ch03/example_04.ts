// functions/api/order-status.ts
export async function onRequestGet(context: { request: Request; env: Record<string, string> }) {
  const sessionId = new URL(context.request.url).searchParams.get("sessionId");
  if (!sessionId || !sessionId.startsWith("cs_")) {
    return new Response(JSON.stringify({ ready: false }), { status: 400 });
  }
  const res = await fetch(
    `${context.env.NEXT_PUBLIC_SUPABASE_URL}/rest/v1/orders?stripe_session_id=eq.${encodeURIComponent(sessionId)}&select=status`,
    { headers: { apikey: context.env.SUPABASE_SERVICE_ROLE_KEY, Authorization: `Bearer ${context.env.SUPABASE_SERVICE_ROLE_KEY}` } }
  );
  const rows = (await res.json()) as Array<{ status: string }>;
  return Response.json({ ready: rows[0]?.status === "fulfilled" });
}
