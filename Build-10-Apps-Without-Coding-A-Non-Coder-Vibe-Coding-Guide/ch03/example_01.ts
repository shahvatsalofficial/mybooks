// functions/api/checkout.ts (Cloudflare Pages Function)
import Stripe from "stripe";

const CATALOG: Record<string, { name: string; unitAmountCents: number }> = {
  "starter-kit": { name: "Vibe Coding Starter Kit", unitAmountCents: 4900 },
  "pro-bundle": { name: "10-App Launchpad Bundle", unitAmountCents: 12900 },
};

export async function onRequestPost(context: { request: Request; env: Record<string, string> }) {
  const { productId, quantity } = (await context.request.json()) as { productId: string; quantity: number };
  const product = CATALOG[productId];
  if (!product || !Number.isInteger(quantity) || quantity < 1 || quantity > 10) {
    return new Response(JSON.stringify({ error: "Invalid product or quantity" }), { status: 400 });
  }

  const stripe = new Stripe(context.env.STRIPE_SECRET_KEY);
  const session = await stripe.checkout.sessions.create({
    mode: "payment",
    line_items: [
      {
        price_data: {
          currency: "usd",
          product_data: { name: product.name },
          unit_amount: product.unitAmountCents,
        },
        quantity,
      },
    ],
    success_url: `${context.env.PUBLIC_SITE_URL}/thank-you?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${context.env.PUBLIC_SITE_URL}/cart`,
  });

  return Response.json({ url: session.url });
}
