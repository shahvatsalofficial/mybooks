#!/usr/bin/env sh
node scripts/sync-rules.mjs --check || exit 1
node scripts/verify-context.mjs || exit 1
if git diff --cached | grep -E "(sk-(ant|proj)|pl_live_)[A-Za-z0-9_-]{12,}" >/dev/null; then
  echo "BLOCKED: Potential API key detected in staged diff."
  exit 1
fi
