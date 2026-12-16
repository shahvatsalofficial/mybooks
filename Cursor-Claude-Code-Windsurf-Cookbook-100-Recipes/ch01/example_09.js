import fs from 'node:fs';
import path from 'node:path';

const rulesDir = '.cursor/rules';
for (const file of fs.readdirSync(rulesDir).filter((f) => f.endsWith('.mdc'))) {
  const raw = fs.readFileSync(path.join(rulesDir, file), 'utf8');
  const lines = raw.split('\n').length;
  if (!raw.startsWith('---\n') || !raw.includes('description:')) {
    throw new Error(`${file}: missing YAML frontmatter or description`);
  }
  if (lines > 150) throw new Error(`${file}: ${lines} lines exceeds 150-line budget`);
}
const wsLen = fs.readFileSync('.windsurfrules', 'utf8').length;
if (wsLen > 6000) throw new Error(`.windsurfrules exceeds 6000 chars (${wsLen})`);
const ignoreRaw = fs.readFileSync('.cursorignore', 'utf8');
if (!ignoreRaw.includes('.env*')) throw new Error('.cursorignore must exclude .env*');
console.log('[OK] Context linter passed all checks.');
