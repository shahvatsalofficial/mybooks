import fs from 'node:fs';
import path from 'node:path';

export function scanPortalDir(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) scanPortalDir(full);
    else if (fs.readFileSync(full, 'utf8').includes('SUPABASE_SERVICE_ROLE_KEY')) {
      throw new Error(`SECURITY_VIOLATION: service_role key referenced in ${full}`);
    }
  }
}
