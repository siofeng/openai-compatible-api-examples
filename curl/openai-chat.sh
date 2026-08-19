#!/usr/bin/env bash
set -euo pipefail

: "${OPENAI_API_KEY:?Set OPENAI_API_KEY}"
: "${OPENAI_BASE_URL:?Set OPENAI_BASE_URL}"
: "${OPENAI_MODEL:?Set OPENAI_MODEL}"

curl --fail-with-body --silent --show-error \
  "${OPENAI_BASE_URL%/}/chat/completions" \
  -H "Authorization: Bearer ${OPENAI_API_KEY}" \
  -H "Content-Type: application/json" \
  --data "$(jq -n \
    --arg model "$OPENAI_MODEL" \
    '{model: $model, messages: [{role: "user", content: "Explain API gateways in one sentence."}]}')" \
  | jq .
