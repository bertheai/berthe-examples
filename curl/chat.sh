#!/usr/bin/env bash
# One chat completion with curl (OpenAI-compatible endpoint).
#   BERTHE_API_URL=https://api.example.com/v1 BERTHE_API_KEY=sk-berthe-live-... ./curl/chat.sh
set -euo pipefail

if [[ -z "${BERTHE_API_URL:-}" || -z "${BERTHE_API_KEY:-}" || "${BERTHE_API_KEY}" == sk-berthe-preview-* ]]; then
  echo "[preview] BERTHE_API_URL or a live BERTHE_API_KEY is not set: nothing was sent." >&2
  echo "[preview] The request below would be POSTed to \$BERTHE_API_URL/chat/completions." >&2
  echo "[preview] Use the Python or JavaScript examples for simulated answers." >&2
fi

BODY='{
  "model": "berthe-mikro-1.0-instruct",
  "messages": [{"role": "user", "content": "Mbote! Yo nani?"}],
  "lang": "ln",
  "stream": false
}'

if [[ -z "${BERTHE_API_URL:-}" || -z "${BERTHE_API_KEY:-}" || "${BERTHE_API_KEY}" == sk-berthe-preview-* ]]; then
  echo "$BODY"
  exit 0
fi

curl -sS "${BERTHE_API_URL%/}/chat/completions" \
  -H "Authorization: Bearer ${BERTHE_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "$BODY"
echo

# Streaming: add "stream": true and pass -N to curl. The server sends
# "data: {...}" lines (Server-Sent Events) and ends with "data: [DONE]".
