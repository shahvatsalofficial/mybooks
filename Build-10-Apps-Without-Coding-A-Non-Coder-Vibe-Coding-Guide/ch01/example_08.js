import fs from "node:fs";
import path from "node:path";

function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (full.includes(`${path.sep}api${path.sep}`)) continue;
    if (entry.isDirectory()) walk(full);
    else if (/\.(ts|tsx)$/.test(entry.name)) {
      const content = fs.readFileSync(full, "utf8");
      if (/OPENAI_API_KEY|sk_live_/.test(content)) {
        console.error(`FAIL: Secret pattern in ${full}`);
        process.exit(1);
      }
    }
  }
}
walk(path.resolve("src"));
console.log("PASS: Recursive client boundary check clean.");
