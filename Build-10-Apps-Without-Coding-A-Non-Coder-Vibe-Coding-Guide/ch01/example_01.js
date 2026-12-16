// verify-boundary.mjs — Scan client files for leaked server env vars
import fs from "node:fs";
import path from "node:path";

const FORBIDDEN = ["OPENAI_API_KEY", "SUPABASE_SERVICE_ROLE_KEY", "STRIPE_SECRET_KEY"];
const target = path.resolve("src/components");

for (const file of fs.readdirSync(target)) {
  const text = fs.readFileSync(path.join(target, file), "utf8");
  for (const key of FORBIDDEN) {
    if (text.includes(key)) {
      console.error(`BLOCKED: ${key} referenced in client file ${file}`);
      process.exit(1);
    }
  }
}
console.log("PASS: Zero server secrets found in client components.");
