// functions/api/stripe-webhook.ts
import Stripe from "stripe";

export async function onRequestPost(context: { request: Request; env: Record<string, string> }) {
  const signature = context.request.headers.get("stripe-signature");
  if (!signature) return new Response("Missing signature", { status: 400 });

  const rawBody = await context.request.text();
  const stripe = new Stripe(context.env.STRIPE_SECRET_KEY);

  let event: Stripe.Event;
  try {
    event = await stripe.webhooks.constructEventAsync(
      rawBody,
      signature,
      context.env.STRIPE_WEBHOOK_SECRET
    );
  } catch (err) {
    return new Response(`Signature failed: ${(err as Error).message}`, { status: 400 });
  }

  if (event.type === "checkout.session.completed") {
    const session = event.data.object as Stripe.Checkout.Session;
    console.log(`FULFILLED: ${session.id} amount=${session.amount_total}`);
  }

  return Response.json({ received: true });
}
