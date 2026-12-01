// tools/lint_playwright.ts
const BANNED: Array<[RegExp, string]> = [
  [/waitForTimeout\s*\(/, "Banned sleep: use waitForResponse or expect()"],
  [/new\s+Promise\([^)]*setTimeout/, "Banned Promise sleep in E2E spec"],
  [/locator\(\s*['"]xpath=/, "Banned XPath: use getByRole/getByTestId"],
  [/locator\(\s*['"]\.[a-z]+-[a-z0-9-]+/, "Fragile CSS class selector"],
];
export function auditSpecSource(filePath: string, source: string): string[] {
  const hits: string[] = [];
  source.split(/\r?\n/).forEach((line, idx) => {
    for (const [rx, msg] of BANNED) if (rx.test(line)) hits.push(`${filePath}:${idx + 1} ${msg}`);
  });
  return hits;
}
