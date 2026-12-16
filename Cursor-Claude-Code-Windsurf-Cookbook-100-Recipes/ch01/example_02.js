import fs from 'node:fs';

const spec = JSON.parse(fs.readFileSync('ai-context.json', 'utf8'));
const banner = `# Auto-generated from ai-context.json — DO NOT EDIT\n`;
const rulesText = spec.invariants.map((r, i) => `${i + 1}. ${r}`).join('\n');

const targets = {
  '.cursor/rules/00-generated.mdc': `---\ndescription: Core invariants\nalwaysApply: true\n---\n${banner}${rulesText}\n`,
  '.windsurfrules': `${banner}${rulesText}\n`,
};

const checkOnly = process.argv.includes('--check');
for (const [file, content] of Object.entries(targets)) {
  if (checkOnly && fs.readFileSync(file, 'utf8') !== content) {
    console.error(`DRIFT DETECTED: ${file}`);
    process.exit(1);
  }
  if (!checkOnly) fs.writeFileSync(file, content, 'utf8');
}
console.log(checkOnly ? 'Context sync verified.' : 'Context files regenerated.');
