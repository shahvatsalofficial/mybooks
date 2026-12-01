// tools/lint_playwright_extended.ts
const FOCUS_PATTERN = /\b(test|describe)\.only\s*\(/;

export function checkFocusedTests(filePath: string, source: string): string[] {
  const hits: string[] = [];
  source.split(/\r?\n/).forEach((line, idx) => {
    if (FOCUS_PATTERN.test(line)) {
      hits.push(`${filePath}:${idx + 1} Banned .only() focus modifier`);
    }
  });
  return hits;
}
