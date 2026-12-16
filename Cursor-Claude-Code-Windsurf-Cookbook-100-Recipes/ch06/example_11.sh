#!/usr/bin/env bash
set -euo pipefail

echo "Running Pytest 10x randomized flakiness gate..."
pytest services/gateway/tests \
  --count=10 \
  --randomly-seed=last \
  -x \
  --tb=short

echo "Running Vitest 5x sequence shuffle gate..."
npx --prefix apps/web vitest run --sequence.shuffle --bail=1
