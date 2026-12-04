#!/usr/bin/env bash
# A chat completion with plain cURL.
set -euo pipefail
: "${AIMROUTE_API_KEY:?Set AIMROUTE_API_KEY first}"

curl -sS https://api.aimroute.ai/v1/chat/completions \
  -H "Authorization: Bearer $AIMROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Say hello in one short sentence."}],
    "max_tokens": 30
  }'
echo
