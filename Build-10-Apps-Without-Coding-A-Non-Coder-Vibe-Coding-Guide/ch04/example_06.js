// scripts/test-whatsapp-webhook.mjs
import crypto from "node:crypto";

const body = JSON.stringify({
  entry: [{ changes: [{ value: { messages: [{ from: "15551234567", text: { body: "Need 25 seats next month" } }] } }] }],
});
const sig = "sha256=" + crypto.createHmac("sha256", process.env.WHATSAPP_APP_SECRET).update(body).digest("hex");

const res = await fetch("http://localhost:3000/api/whatsapp/webhook", {
  method: "POST",
  headers: { "Content-Type": "application/json", "x-hub-signature-256": sig },
  body,
});
console.log(res.status, await res.text());
