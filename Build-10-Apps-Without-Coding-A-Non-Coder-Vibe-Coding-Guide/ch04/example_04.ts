// src/lib/send-whatsapp.ts
export async function sendWhatsAppReply(toPhone: string, bodyText: string) {
  const phoneId = process.env.WHATSAPP_PHONE_NUMBER_ID!;
  const res = await fetch(`https://graph.facebook.com/v21.0/${phoneId}/messages`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.WHATSAPP_ACCESS_TOKEN}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      messaging_product: "whatsapp",
      to: toPhone,
      type: "text",
      text: { body: bodyText },
    }),
    signal: AbortSignal.timeout(4000),
  });
  if (!res.ok) throw new Error(`WhatsApp API ${res.status}`);
  return res.json();
}
