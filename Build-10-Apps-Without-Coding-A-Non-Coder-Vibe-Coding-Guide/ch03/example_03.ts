// Inside checkout.session.completed branch of stripe-webhook.ts
const { data: signed } = await admin.storage
  .from("downloads")
  .createSignedUrl("vibe-starter-kit.zip", 900);

await admin.from("orders").insert({
  stripe_session_id: session.id,
  customer_email: session.customer_details?.email ?? "unknown",
  product_id: session.metadata?.productId ?? "starter-kit",
  amount_total_cents: session.amount_total ?? 0,
  status: "fulfilled",
});
console.log(`DISPATCHED: ${session.id} signedUrlReady=${Boolean(signed?.signedUrl)}`);
