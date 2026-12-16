import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const schemaPath = path.resolve("../../services/gateway/openapi.json");
const outPath = path.resolve("src/schema.d.ts");

execSync(
  `python -c "import json; from app.main import app; print(json.dumps(app.openapi()))" > "${schemaPath}"`,
  { cwd: path.resolve("../../services/gateway"), stdio: "inherit" }
);

execSync(`npx openapi-typescript "${schemaPath}" -o "${outPath}"`, { stdio: "inherit" });

const generated = fs.readFileSync(outPath, "utf-8");
if (!generated.includes("export interface paths")) {
  throw new Error("OpenAPI TypeScript generation failed: missing paths interface");
}
console.log(`Synced OpenAPI types to ${outPath} (${generated.length} bytes)`);
